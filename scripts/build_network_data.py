#!/usr/bin/env python3
"""Extract the deity/lineage network into JSONL fact-source files.

Source: Pan's `诸佛菩萨关系网络图` D3 single-file HTML (2026-12-27).

This script only RESTRUCTURES what the source already asserts, plus adds an
English label layer. It does not invent Sanskrit or Tibetan names.

English policy
--------------
`en` is filled from one of three places, and `en_basis` records which:

  "sanskrit"   the source already carries a Sanskrit name; the standard
               English rendering follows it directly (Avalokiteśvara ->
               Avalokiteśvara). No new claim is made.
  "pinyin"     a Chinese figure with no Sanskrit/Tibetan name. English is the
               Hanyu Pinyin romanisation of the Chinese characters the source
               gives, plus an epithet translated from the source's own `d`
               field. Romanisation is mechanical, not a historical claim.
  "literal"    an epithet or group title translated literally from Chinese.

Anything that would require asserting a traditional Japanese/Korean reading,
a Tibetan rendering of a Chinese master's name, or a birth/death date not in
the source is NOT added here. Those need a cited source and are left for a
reviewer; `needs_review` flags them.

Run:  python3 scripts/build_network_data.py <source.html>
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

OUT_DIR = pathlib.Path(__file__).resolve().parents[1] / "docs" / "network-data"

# ---------------------------------------------------------------------------
# English for the 14 lineage groups. Literal renderings of the Chinese labels.
# ---------------------------------------------------------------------------
GROUP_EN = {
    "b": "Buddhas & Primordial",
    "p": "Bodhisattvas",
    "y": "Yidam & Wrathful",
    "h": "Dharma Protectors",
    "f": "Śākyamuni's Family",
    "d": "Ten Great Disciples",
    "m": "Indian Masters",
    "ni": "Nyingma & Early Diffusion",
    "ka": "Kagyü",
    "sa": "Sakya",
    "ge": "Kadam & Geluk",
    "jo": "Jonang",
    "ch": "Chinese — Chan & Doctrinal",
    "jt": "Chinese — Pure Land & Esoteric",
}

# ---------------------------------------------------------------------------
# English labels for nodes carrying NO Sanskrit and NO Tibetan in the source.
# Pinyin romanisation of the source's own characters + an epithet drawn from
# the source's own description field. No dates, no Japanese/Korean readings:
# those are not in the source and would be my assertion, not its.
# ---------------------------------------------------------------------------
EN_PINYIN = {
    "huike":       "Huike — Second Chan Patriarch",
    "daoxin":      "Daoxin — Fourth Chan Patriarch",
    "hongren":     "Hongren — Fifth Chan Patriarch",
    "huineng":     "Huineng — Sixth Chan Patriarch",
    "shenxiu":     "Shenxiu — Northern School",
    "huairang":    "Nanyue Huairang",
    "xingsi":      "Qingyuan Xingsi",
    "mazu":        "Mazu Daoyi — Hongzhou school",
    "baizhang":    "Baizhang Huaihai — monastic rule",
    "linji":       "Linji Yixuan — founder of the Linji school",
    "dongshan":    "Dongshan Liangjie — founder of the Caodong school",
    "zhiyi":       "Zhiyi — founder of Tiantai",
    "jizang":      "Jizang — Sanlun synthesis",
    "dushun":      "Dushun — first Huayan patriarch",
    "fazang":      "Fazang — third Huayan patriarch",
    "xuanzang":    "Xuanzang — pilgrim and translator",
    "kuiji":       "Kuiji — founder of the Ci'en (Yogācāra) school",
    "daoxuan":     "Daoxuan — Nanshan Vinaya school",
    "huiyuan":     "Huiyuan — White Lotus society, Mt. Lu",
    "tanluan":     "Tanluan — Pure Land commentator",
    "daochuo":     "Daochuo — Pure Land",
    "shandao":     "Shandao — founder of Pure Land practice",
    "yanshou":     "Yongming Yanshou — Chan and Pure Land joined",
    "zhuhong":     "Lianchi Zhuhong",
    "zhixu":       "Ouyi Zhixu",
    "yinguang":    "Yinguang — thirteenth Pure Land patriarch",
    "huiguo":      "Huiguo — Qinglong temple ācārya",
    "kukai":       "Kūkai — founder of Shingon",
}

# A handful of nodes carry a Tibetan name but no Sanskrit, and are Tibetan
# historical figures; English is the standard transliteration of the Tibetan.
EN_FROM_TIBETAN = {
    "songtsen":    "Songtsen Gampo",
    "dalai":       "Dalai Lama",
    "panchen":     "Panchen Lama",
    "trisong":     "Trisong Detsen",
    "yeshe":       "Yeshe Tsogyal",
    "vairotsana":  "Vairotsana — translator",
    "longchen":    "Longchenpa",
    "jigme":       "Jigme Lingpa",
    "marpa":       "Marpa the Translator",
    "mila":        "Milarepa",
    "gampopa":     "Gampopa",
    "karmapa":     "Karmapa Düsum Khyenpa",
    "drogmi":      "Drogmi the Translator",
    "khon":        "Khön Könchok Gyalpo",
    "sachen":      "Sachen Kunga Nyingpo",
    "dragpa":      "Drakpa Gyaltsen",
    "sapan":       "Sakya Paṇḍita",
    "phagpa":      "Phagpa",
    "yumo":        "Yumo Mikyö Dorje",
    "dolpopa":     "Dolpopa",
    "dromton":     "Dromtönpa",
    "gyaltsab":    "Gyaltsab Je",
    "khedrup":     "Khedrup Je",
    "gendun":      "Gendun Drup",
    "tsongkhapa":  "Tsongkhapa",
    "atisa":       "Atiśa",
}

# Nodes whose Sanskrit IS the accepted English form need no table: we use `sk`.
# Shared-name traps that must be stated on the page rather than silently fixed.
HOMONYMS = {
    "kunzang": "Shares the Sanskrit name Samantabhadra and the Tibetan "
               "ཀུན་ཏུ་བཟང་པོ with the bodhisattva Samantabhadra (node "
               "'samanta'), but denotes the Nyingma primordial buddha. Not a "
               "data-entry error.",
    "samanta": "Shares the Sanskrit name Samantabhadra and the Tibetan "
               "ཀུན་ཏུ་བཟང་པོ with the primordial buddha Samantabhadra "
               "(node 'kunzang'), but denotes the bodhisattva of the eight. "
               "Not a data-entry error.",
}

NODE_RE = re.compile(
    r"\{id:'([a-z0-9_]+)',cn:'([^']*)',sk:'([^']*)',tb:'([^']*)',g:'([a-z]+)',"
    r"(?:pin:\[(-?\d+),(-?\d+)\]|ax:\[(-?\d+),(-?\d+)\]),d:'([^']*)'\}"
)
GROUP_RE = re.compile(r"(\w+):\{n:'([^']*)',c:'(#[0-9A-Fa-f]{6})'\}")
LINK_RE = re.compile(r"\['([a-z0-9_]+)','([a-z0-9_]+)','([^']*)'\]")


def english_for(nid: str, sk: str, tb: str) -> tuple[str, str, bool]:
    """Return (en, basis, needs_review)."""
    if nid in EN_PINYIN:
        return EN_PINYIN[nid], "pinyin", False
    if nid in EN_FROM_TIBETAN:
        return EN_FROM_TIBETAN[nid], "tibetan", False
    if sk:
        return sk, "sanskrit", False
    # No Sanskrit, no table entry: do not guess.
    return "", "none", True


def main(src_path: str) -> int:
    src = pathlib.Path(src_path).read_text(encoding="utf-8")

    groups = GROUP_RE.findall(src)
    nodes = NODE_RE.findall(src)
    links = LINK_RE.findall(src)
    if len(nodes) != 132 or len(links) != 168 or len(groups) != 14:
        print(
            f"ABORT: expected 132/168/14, parsed "
            f"{len(nodes)}/{len(links)}/{len(groups)}",
            file=sys.stderr,
        )
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    with (OUT_DIR / "groups.jsonl").open("w", encoding="utf-8") as fh:
        for gid, zh, colour in groups:
            fh.write(json.dumps({
                "id": gid, "zh": zh, "en": GROUP_EN.get(gid, ""),
                "colour": colour,
            }, ensure_ascii=False) + "\n")

    n_review = 0
    with (OUT_DIR / "nodes.jsonl").open("w", encoding="utf-8") as fh:
        for (nid, cn, sk, tb, g, px, py, ax, ay, d) in nodes:
            en, basis, review = english_for(nid, sk, tb)
            n_review += bool(review)
            rec = {
                "id": nid,
                "zh": cn,
                "en": en,
                "en_basis": basis,
                "sa": sk,
                "bo": tb,
                "group": g,
                "note_zh": d,
            }
            if px:
                rec["pin"] = [int(px), int(py)]
            else:
                rec["anchor"] = [int(ax), int(ay)]
            if nid in HOMONYMS:
                rec["homonym_warning"] = HOMONYMS[nid]
            if review:
                rec["needs_review"] = "⟨བརྟག⟩ no English label from a cited source"
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    with (OUT_DIR / "links.jsonl").open("w", encoding="utf-8") as fh:
        for a, b, rel in links:
            fh.write(json.dumps(
                {"a": a, "b": b, "rel_zh": rel}, ensure_ascii=False) + "\n")

    print(f"groups {len(groups)}  nodes {len(nodes)}  links {len(links)}")
    print(f"nodes still needing a cited English label: {n_review}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
