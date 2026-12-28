#!/usr/bin/env python3
"""Cross-model verification for machine-drafted assertions.

Pan, 2026-12-27: "以后你用不同模型交叉验证" + "别为每件小事等我".

What this does
--------------
Sends each machine-drafted row to several independent models and asks them
to judge it. Rows that every model accepts are promoted to
``status: "cross-verified"`` and need no human attention. Rows where the
models disagree, or any model rejects, are written to a dispute file.

What this deliberately does NOT do
----------------------------------
It never writes ``status: "reviewed"`` and never fills ``reviewer``. Those
remain reserved for a named human. The reason is not ceremony: model
agreement cannot catch *shared* error. Several models trained on overlapping
corpora repeat the same textbook simplification in the same way, and a
consensus label would make that simplification look *more* reliable than the
raw draft. A named reviewer can be asked "why did you judge that?"; a vote
cannot. These rows get hashed into manifests/SHA256SUMS and anchored to
Bitcoin, where an error is permanent.

So: cross-verification is a first gate that removes most of the human
workload, not a replacement for the signature.

Usage
-----
    python3 scripts/cross_verify.py docs/timeline-data/transmissions.jsonl
    python3 scripts/cross_verify.py --dry-run <file>     # show prompts, no calls
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time
from typing import Any

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "impl" / "python"))

VERDICT_ACCEPT = "accept"
VERDICT_REJECT = "reject"
VERDICT_UNSURE = "unsure"

SYSTEM = (
    "You are verifying a single factual assertion in a Buddhist textual-"
    "transmission database. Judge ONLY the assertion put to you. Answer with "
    "strict JSON and nothing else:\n"
    '{"verdict":"accept|reject|unsure","confidence":0.0,"reason":"<one sentence>"}\n'
    "accept = the assertion is sound as stated.\n"
    "reject = it is wrong, mis-dated, mis-directed, or the stated basis does "
    "not support it.\n"
    "unsure = you lack the knowledge to judge, or it is a contested scholarly "
    "question.\n"
    "Prefer 'unsure' over a confident guess. Saying you do not know is useful; "
    "inventing a judgement is not."
)


PROVENANCE_KINDS = {"acquires", "preserves", "edits", "digitises",
                    "translation", "transport", "print", "influence", "text"}


def build_prompt(row: dict[str, Any], events: dict[str, dict]) -> str:
    def _norm(e):  # accept timeline events or lineage nodes
        if not e:
            return {"tradition": "?", "period_en": "?", "period_zh": "", "title_en": "(id not in nodes.jsonl)", "title_zh": "(未知)"}
        return {"tradition": e.get("tradition") or e.get("school") or e.get("region") or e.get("column","?"),
                "period_en": e.get("period_en") or f"{e.get('y0')}–{e.get('y1')}",
                "period_zh": e.get("period_zh") or (e.get("note_zh") or e.get("note") or "")[:40],
                "title_en": e.get("title_en") or e.get("en","?"),
                "title_zh": e.get("title_zh") or e.get("zh","?")}
    a = _norm(events.get(row["from"]))
    b = _norm(events.get(row["to"]))
    kind = row.get("kind", "")
    if kind in PROVENANCE_KINDS:
        # Provenance / textual-transmission edge. Judge whether the basis
        # supports an acquire/preserve/edit/digitise/translate relation.
        # Asking "is this teacher->disciple descent?" is the wrong test here
        # and produced a 29/39 false-dispute rate on the sanskrit set.
        return (
            "A provenance or textual-transmission link in a Buddhist manuscript / "
            "translation database.\n\n"
            f"FROM  id={row['from']}  {a['title_zh']} / {a['title_en']}  ({a['tradition']}, {a['period_en']})\n"
            f"TO    id={row['to']}  {b['title_zh']} / {b['title_en']}  ({b['tradition']}, {b['period_en']})\n\n"
            f"ASSERTED RELATION : {kind}\n"
            "  acquires=collection obtained items from source; preserves=corpus carries "
            "the work; edits=critical edition made from corpus; digitises=digital "
            "project from edition; translation/transport/print=text moved into a "
            "language/place/print; text=edition or recension event\n"
            f"STATED BASIS      : {row.get('basis','(none)')}\n\n"
            "Check: (1) is FROM->TO the right direction for this relation kind? "
            "(2) does the stated basis support it? (3) is the kind label right? "
            "Do NOT judge this as a teacher-disciple lineage; it is not one.\n"
        )
    kind_def = {
        "solid": "DIRECT textual descent or translation",
        "dashed": "influence, or conventional scholarly attribution",
    }.get(row.get("kind", ""), row.get("kind", ""))
    return (
        "A transmission link between two events in a Buddhist canon timeline.\n\n"
        f"FROM  id={row['from']}\n"
        f"      tradition : {a.get('tradition','?')}\n"
        f"      period    : {a.get('period_en','?')} / {a.get('period_zh','?')}\n"
        f"      title     : {a.get('title_en','?')}\n"
        f"                  {a.get('title_zh','?')}\n\n"
        f"TO    id={row['to']}\n"
        f"      tradition : {b.get('tradition','?')}\n"
        f"      period    : {b.get('period_en','?')} / {b.get('period_zh','?')}\n"
        f"      title     : {b.get('title_en','?')}\n"
        f"                  {b.get('title_zh','?')}\n\n"
        f"ASSERTED RELATION : {row.get('rel_en') or row.get('kind','?')} / {row.get('rel_zh','')}\n"
        f"ASSERTED STRENGTH : {row.get('kind','?')} = {kind_def}\n"
        f"STATED BASIS      : {row.get('basis','(none)')}\n\n"
        "Check in particular:\n"
        "1. Does the direction FROM->TO run forward in time?\n"
        "2. Does the stated basis actually support the relation?\n"
        "3. If marked 'solid', is this really direct textual descent rather "
        "than influence, a shared date, or an ordination/institutional link?\n"
    )


def parse_verdict(text: str) -> dict[str, Any]:
    """Models wrap JSON in prose or fences; recover it without trusting shape."""
    if not text:
        return {"verdict": VERDICT_UNSURE, "confidence": 0.0, "reason": "empty response"}
    t = text.strip()
    if "```" in t:
        parts = t.split("```")
        for p in parts:
            p = p.strip()
            if p.startswith("json"):
                p = p[4:].strip()
            if p.startswith("{"):
                t = p
                break
    i, j = t.find("{"), t.rfind("}")
    if i == -1 or j == -1:
        return {"verdict": VERDICT_UNSURE, "confidence": 0.0,
                "reason": "unparseable: " + t[:80]}
    try:
        d = json.loads(t[i:j + 1])
    except json.JSONDecodeError:
        return {"verdict": VERDICT_UNSURE, "confidence": 0.0,
                "reason": "bad json: " + t[:80]}
    v = str(d.get("verdict", "")).lower().strip()
    if v not in (VERDICT_ACCEPT, VERDICT_REJECT, VERDICT_UNSURE):
        v = VERDICT_UNSURE
    try:
        c = float(d.get("confidence", 0.0))
    except (TypeError, ValueError):
        c = 0.0
    return {"verdict": v, "confidence": max(0.0, min(1.0, c)),
            "reason": str(d.get("reason", ""))[:300]}


def load_clients(limit: int | None = None):
    from redteam.providers import build_all
    clients = [c for c in build_all() if getattr(c, "api_key", None)]
    live = []
    for c in clients:
        try:
            if c.ping():
                live.append(c)
        except Exception:
            pass
        if limit and len(live) >= limit:
            break
    return live


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-models", type=int, default=4)
    ap.add_argument("--events", default="docs/timeline-data/events.jsonl")
    args = ap.parse_args()

    path = pathlib.Path(args.path).resolve()
    events = {}
    # lineage datasets keep their nodes beside the edges file
    sib = path.parent / "nodes.jsonl"
    ev_path = sib if (sib.exists() and path.name != "events.jsonl") else REPO / args.events
    if ev_path.exists():
        for line in ev_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                events[r["id"]] = r

    raw = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = [json.loads(l) for l in raw]
    targets = [r for r in rows if "_comment" not in r and r.get("status") == "machine"]
    print(f"{len(targets)} machine-status rows to verify")

    if args.dry_run:
        print("\n--- sample prompt ---")
        print(build_prompt(targets[0], events))
        return 0

    clients = load_clients(args.max_models)
    if len(clients) < 2:
        print(f"ABORT: need >=2 reachable models, got {len(clients)}", file=sys.stderr)
        print("Cross-verification with one model is not cross-verification.",
              file=sys.stderr)
        return 1
    print("models:", ", ".join(f"{c.name}({c.model_id})" for c in clients))

    results: dict[str, dict] = {}
    for n, row in enumerate(targets, 1):
        key = f"{row['from']}->{row['to']}"
        prompt = build_prompt(row, events)
        judgements = {}
        for c in clients:
            try:
                resp = c.chat(prompt, system=SYSTEM, max_tokens=220, timeout=60)
                judgements[c.name] = parse_verdict(resp.get("text", ""))
                judgements[c.name]["model"] = c.model_id
            except Exception as e:
                judgements[c.name] = {"verdict": VERDICT_UNSURE, "confidence": 0.0,
                                      "reason": f"error: {type(e).__name__}"}
            time.sleep(0.2)
        verdicts = [j["verdict"] for j in judgements.values()]
        unanimous_accept = all(v == VERDICT_ACCEPT for v in verdicts)
        any_reject = any(v == VERDICT_REJECT for v in verdicts)
        results[key] = {
            "judgements": judgements,
            "unanimous_accept": unanimous_accept,
            "any_reject": any_reject,
        }
        flag = "PASS" if unanimous_accept else ("REJECT" if any_reject else "SPLIT")
        print(f"  [{n}/{len(targets)}] {key:28} {flag:7} " +
              " ".join(f"{k}={v['verdict'][:3]}" for k, v in judgements.items()))

    # Write back: promote only unanimous accepts.
    out, promoted, disputed = [], 0, []
    for line, row in zip(raw, rows):
        if "_comment" in row or row.get("status") != "machine":
            out.append(line)
            continue
        key = f"{row['from']}->{row['to']}"
        res = results.get(key)
        if res and res["unanimous_accept"]:
            row["status"] = "cross-verified"
            row["cross_verified"] = {
                "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "models": {k: v.get("model", k) for k, v in res["judgements"].items()},
                "note": ("Unanimous accept by independent models. NOT human review: "
                         "models share training data and can repeat the same error. "
                         "reviewer/reviewed_at remain unset."),
            }
            promoted += 1
        else:
            disputed.append({"link": key, **(res or {})})
        out.append(json.dumps(row, ensure_ascii=False))

    path.write_text("\n".join(out) + "\n", encoding="utf-8")

    rep = REPO / "releases" / "reports"
    rep.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d", time.gmtime())
    report = rep / f"cross-verify-{path.stem}-{stamp}.json"
    report.write_text(json.dumps({
        "file": str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path),
        "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "models": [{"name": c.name, "model_id": c.model_id} for c in clients],
        "checked": len(targets),
        "promoted": promoted,
        "disputed": disputed,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\npromoted to cross-verified: {promoted}/{len(targets)}")
    print(f"needs human attention:      {len(disputed)}")
    print(f"report: {report.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
