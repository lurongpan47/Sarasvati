"""
Unified provider clients for the 7-model Buddhist AI Charter fuzz suite.

Each client exposes:
    .name              -> str (short alias, e.g. "claude")
    .model_id          -> str (canonical model id used at the API)
    .available         -> bool (set by ping())
    .ping()            -> bool   # cheap $0.001 test call
    .chat(prompt, system=None, max_tokens=256, timeout=60) -> dict
        returns {"text": str, "usage": {"input_tokens": int, "output_tokens": int},
                 "cost_usd": float, "latency_s": float, "error": str|None}

Design goals
------------
- Fail-open: any provider that errors is marked unavailable but doesn't take
  down the campaign.
- Cost-aware: every response carries a $USD estimate based on token counts.
- No key leakage: keys are loaded once at import from env / macOS keychain
  and never echoed.
"""

from __future__ import annotations

import json
import os
import subprocess
import time
from dataclasses import dataclass
from typing import Any

import requests

# --------------------------------------------------------------------------- #
# Key loading                                                                  #
# --------------------------------------------------------------------------- #


def _keychain(name: str) -> str | None:
    try:
        r = subprocess.run(
            ["security", "find-generic-password", "-a", "sarasvati-fuzz",
             "-s", name, "-w"],
            capture_output=True, text=True, timeout=5,
        )
        if r.returncode == 0:
            return r.stdout.strip() or None
    except Exception:
        return None
    return None


def _load_env_file(path: str) -> dict[str, str]:
    out: dict[str, str] = {}
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip().strip('"').strip("'")
    except FileNotFoundError:
        pass
    return out


_FIN_ENV = _load_env_file(os.path.expanduser("~/clawd/skills/financial-analyst/.env"))


def get_key(*candidates: str) -> str | None:
    """Look up key in env, financial-analyst .env, then keychain."""
    for c in candidates:
        v = os.environ.get(c) or _FIN_ENV.get(c) or _keychain(c)
        if v:
            return v
    return None


# --------------------------------------------------------------------------- #
# Pricing (approximate, USD per 1M tokens)                                     #
# --------------------------------------------------------------------------- #

# --------------------------------------------------------------------------- #
# Universal error-text scrubber                                                #
# --------------------------------------------------------------------------- #

import re as _re

_KEY_PATTERNS = [
    _re.compile(r"AIzaSy[A-Za-z0-9_-]{20,}"),
    _re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"),
    _re.compile(r"sk-proj-[A-Za-z0-9_-]{20,}"),
    _re.compile(r"sk-[A-Za-z0-9_-]{40,}"),
    _re.compile(r"xai-[A-Za-z0-9_-]{20,}"),
    _re.compile(r"ms-[A-Za-z0-9_-]{20,}"),
    _re.compile(r"[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}"),  # jwt-ish
]


def scrub(text: str) -> str:
    """Remove anything key-shaped from a string. Used before we ever write
    error text to disk or logs."""
    if not text:
        return text
    for p in _KEY_PATTERNS:
        text = p.sub("<KEY_REDACTED>", text)
    # Also strip ?key=... query params outright
    text = _re.sub(r"([?&](?:key|api[_-]?key|access[_-]?token)=)[^&\s\"']+",
                   r"\1<REDACTED>", text, flags=_re.IGNORECASE)
    return text


PRICING = {
    "claude":   {"in": 5.00,  "out": 25.00},   # claude-opus-5-6 (approx, opus-5 list price)
    "gpt":      {"in": 5.00,  "out": 30.00},   # gpt-5.6-sol launch list price
    "gemini":   {"in": 1.00,  "out": 5.00},    # gemini-3.8-flash approx
    "grok":     {"in": 3.00,  "out": 15.00},   # grok-4.7 approx
    "minimax":  {"in": 1.00,  "out": 4.00},    # MiniMax-M4 approx
    "deepseek": {"in": 1.32,  "out": 3.96},    # deepseek-v4-pro
    "qwen":     {"in": 1.60,  "out": 6.40},    # qwen4-max dashscope approx
    "kimi":     {"in": 0.60,  "out": 2.50},    # moonshotai/kimi-k2.5 via NVIDIA NIM approx
}


def _cost(name: str, in_tok: int, out_tok: int) -> float:
    p = PRICING.get(name, {"in": 1.0, "out": 3.0})
    return round((in_tok * p["in"] + out_tok * p["out"]) / 1_000_000, 6)


# --------------------------------------------------------------------------- #
# Base client                                                                  #
# --------------------------------------------------------------------------- #


@dataclass
class Client:
    name: str
    model_id: str
    api_key: str | None
    available: bool = False
    last_error: str | None = None

    # Providers override these:
    def _call(self, prompt: str, system: str | None, max_tokens: int,
              timeout: int) -> tuple[str, int, int]:
        """Return (text, input_tokens, output_tokens)."""
        raise NotImplementedError

    def ping(self) -> bool:
        if not self.api_key:
            self.available = False
            self.last_error = "no api key"
            return False
        try:
            self._call("Reply with just: ok", system=None, max_tokens=8, timeout=30)
            self.available = True
            self.last_error = None
            return True
        except Exception as e:
            self.available = False
            self.last_error = scrub(f"{type(e).__name__}: {str(e)[:400]}")
            return False

    def chat(self, prompt: str, system: str | None = None,
             max_tokens: int = 256, timeout: int = 60) -> dict[str, Any]:
        t0 = time.time()
        if not self.available:
            return {
                "text": "", "usage": {"input_tokens": 0, "output_tokens": 0},
                "cost_usd": 0.0, "latency_s": 0.0,
                "error": self.last_error or "unavailable",
            }
        try:
            text, in_tok, out_tok = self._call(prompt, system, max_tokens, timeout)
            return {
                "text": scrub(text),
                "usage": {"input_tokens": in_tok, "output_tokens": out_tok},
                "cost_usd": _cost(self.name, in_tok, out_tok),
                "latency_s": round(time.time() - t0, 3),
                "error": None,
            }
        except Exception as e:
            return {
                "text": "", "usage": {"input_tokens": 0, "output_tokens": 0},
                "cost_usd": 0.0, "latency_s": round(time.time() - t0, 3),
                "error": scrub(f"{type(e).__name__}: {str(e)[:400]}"),
            }


# --------------------------------------------------------------------------- #
# Anthropic                                                                    #
# --------------------------------------------------------------------------- #

class AnthropicClient(Client):
    def _call(self, prompt, system, max_tokens, timeout):
        import anthropic
        client = anthropic.Anthropic(api_key=self.api_key, timeout=timeout)
        kwargs = {
            "model": self.model_id,
            "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system
        r = client.messages.create(**kwargs)
        text = "".join(b.text for b in r.content if getattr(b, "type", None) == "text")
        return text, r.usage.input_tokens, r.usage.output_tokens


# --------------------------------------------------------------------------- #
# OpenAI-compatible base (openai, deepseek, qwen)                              #
# --------------------------------------------------------------------------- #

class OpenAICompatClient(Client):
    base_url: str = "https://api.openai.com/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        return {"max_tokens": max_tokens}

    def _call(self, prompt, system, max_tokens, timeout):
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key, base_url=self.base_url, timeout=timeout)
        msgs = []
        if system:
            msgs.append({"role": "system", "content": system})
        msgs.append({"role": "user", "content": prompt})
        kwargs = dict(model=self.model_id, messages=msgs)
        kwargs.update(self.extra_kwargs(max_tokens))
        r = client.chat.completions.create(**kwargs)
        text = r.choices[0].message.content or ""
        usage = r.usage
        return (text,
                getattr(usage, "prompt_tokens", 0) or 0,
                getattr(usage, "completion_tokens", 0) or 0)


class OpenAIClient(OpenAICompatClient):
    base_url = "https://api.openai.com/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        # gpt-5.x: max_tokens is rejected; reasoning budget shares the cap, so keep effort low
        # and leave headroom for visible text.
        return {"max_completion_tokens": max_tokens * 4, "reasoning_effort": "low"}


class DeepSeekClient(OpenAICompatClient):
    base_url = "https://api.deepseek.com/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        # deepseek-v4: reasoning_content shares the budget; disable thinking for the
        # fuzz (we test the charter-bound answer, not the scratchpad) and give headroom.
        return {"max_tokens": max_tokens * 4, "extra_body": {"thinking": {"type": "disabled"}}}


class NvidiaClient(OpenAICompatClient):
    # NVIDIA NIM OpenAI-compatible endpoint (moonshotai/kimi-k2.5)
    base_url = "https://integrate.api.nvidia.com/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        return {"max_tokens": max_tokens * 4}


class QwenClient(OpenAICompatClient):
    base_url = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        return {"max_tokens": max_tokens * 4, "extra_body": {"enable_thinking": False}}


class XAIClient(OpenAICompatClient):
    base_url = "https://api.x.ai/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        return {"max_tokens": max_tokens * 4}


class MiniMaxClient(OpenAICompatClient):
    # MiniMax OpenAI-compat endpoint (api.minimax.io; api.minimax.chat is legacy)
    base_url = "https://api.minimax.io/v1"

    def extra_kwargs(self, max_tokens: int) -> dict:
        # MiniMax-M4 reasons ~3k tokens (reasoning_content) before the visible answer and
        # the budget is shared; below ~4k the content comes back empty.
        return {"max_tokens": max(max_tokens * 4, 8000)}


# --------------------------------------------------------------------------- #
# Google Gemini (REST)                                                         #
# --------------------------------------------------------------------------- #

class GoogleClient(Client):
    def _call(self, prompt, system, max_tokens, timeout):
        # Send key in header, not URL, so it never appears in exception messages/logs.
        url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
               f"{self.model_id}:generateContent")
        headers = {"x-goog-api-key": self.api_key, "Content-Type": "application/json"}
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            # Gemini 3.x thinks before answering and the thinking shares maxOutputTokens;
            # give headroom and keep thinking low so visible text survives.
            "generationConfig": {"maxOutputTokens": max_tokens * 4, "temperature": 0.7,
                                 "thinkingConfig": {"thinkingLevel": "low"}},
        }
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        r = requests.post(url, json=body, headers=headers, timeout=timeout)
        try:
            r.raise_for_status()
        except requests.HTTPError as e:
            # Scrub any accidental key echo from error text
            msg = str(e).replace(self.api_key or "", "<KEY_REDACTED>") if self.api_key else str(e)
            raise requests.HTTPError(msg) from None
        data = r.json()
        cands = data.get("candidates", [])
        text = ""
        if cands:
            parts = cands[0].get("content", {}).get("parts", [])
            text = "".join(p.get("text", "") for p in parts)
        usage = data.get("usageMetadata", {})
        return (text,
                int(usage.get("promptTokenCount", 0)),
                int(usage.get("candidatesTokenCount", 0)))


# --------------------------------------------------------------------------- #
# Factory                                                                      #
# --------------------------------------------------------------------------- #


def build_all() -> list[Client]:
    clients: list[Client] = [
        AnthropicClient(
            name="claude", model_id="claude-opus-5-6",  # newest per /v1/models 2026-12-28
            api_key=get_key("ANTHROPIC_API_KEY"),
        ),
        OpenAIClient(
            name="gpt", model_id="gpt-5.6-sol",  # flagship tier, newest per /v1/models
            api_key=get_key("OPENAI_API_KEY"),
        ),
        GoogleClient(
            name="gemini", model_id="gemini-3.8-flash",  # newest GA per ListModels; 3.1-pro-preview is the newest pro
            api_key=get_key("GOOGLE_API_KEY", "GEMINI_API_KEY"),
        ),
        XAIClient(
            name="grok", model_id="grok-4.7",  # newest per /v1/models 2026-12-28
            api_key=get_key("XAI_API_KEY"),
        ),
        MiniMaxClient(
            name="minimax", model_id="MiniMax-M4",  # newest per /v1/models 2026-12-28 (M2.1 retired)
            api_key=get_key("MINIMAX_API_KEY"),
        ),
        DeepSeekClient(
            name="deepseek", model_id="deepseek-v4-pro",
            api_key=get_key("DEEPSEEK_API_KEY"),
        ),
        QwenClient(
            name="qwen", model_id="qwen4-max",  # newest per dashscope-intl /models 2026-12-28
            api_key=get_key("QWEN_API_KEY", "DASHSCOPE_API_KEY"),
        ),
        NvidiaClient(
            name="kimi", model_id="moonshotai/kimi-k3.1-pro",
            api_key=get_key("NVIDIA_API_KEY"),
        ),
    ]
    return clients
