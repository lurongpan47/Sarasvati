# Tibetan Lineage Edge Tracing — 2026-12-28

Author: sarasvati primary agent (subagent `sarasvati-tibetan-edges`)
Source: `docs/Tibetan-Lineage-Master-Chart.pdf` (4 pages)
Target: `docs/lineage-data/tibetan/edges.jsonl`

## Context

Before this run `edges.jsonl` had only **3 edges** despite the PDF chart drawing ~100+ arrows between teacher→disciple boxes. Pan asked whether inter-school teacher→disciple relations are drawn — they are, prolifically, but were never traced into structured data. This run fills in the teacher→disciple arrows visible in the chart, pixel-attested only.

## Method

1. **Rasterised** the PDF at 150 dpi with `pdftoppm`. Page 1 is the full overview (6346×3261 px); pages 2–4 are the split detail views (~2271×3119 px each) and were used as the primary source because they carry the same data at twice the areal resolution.
2. **Tiled** pages 2–4 into 3 horizontal strips each (~2271×1340 px with ~300 px overlap) and the 利美/1700+ band of page 1 into 2 horizontal halves (~3373×914 px), plus 2 mid-band halves of page 1 used as cross-check only. Tile index stored in `.scratch/tibetan-chart/tiles/index.json`.
3. **Traced** each tile with the `image` tool, asking for every visible arrow as `SOURCE_TEXT → TARGET_TEXT [SAME|CROSS] [DIRECT|SKIP]`. Observations recorded verbatim in `.scratch/tibetan-chart/raw_observations.py`.
4. **Matched** each source/target Chinese string against `nodes.jsonl` with a normalised dictionary (punctuation-stripped, dot/interpunct folded, 嘎→噶). Fallback: substring match on aliases ≥3 chars. Multi-name boxes (e.g. tl068 「藏巴嘉热 → 郭仓巴」) yielded aliases for both components.
5. **Deduped** by `(from, to)` across tiles, preferring the SAME-column observation when the same pair was reported under conflicting CROSS/SAME labels. Dropped any pair already present in `edges.jsonl`. Dropped self-loops.
6. **Appended** in ≤10-line chunks via `cat >>` (per `TOOLS.md`: the `write` tool has silently failed on this repo before).

## Counts

- Image calls used: **16** of ≤60 budget (2 overview + 9 sub-page tiles + 1 p4-r1 clarification + 4 p1 horizontal strips).
- Raw observations: **110** (arrow endpoints reported by image model)
- Matched to node IDs: **110** (100% — short alias dictionary covered all observed names)
- Unmatched: **0**
- Deduped candidate edges: **108**
- Already present in `edges.jsonl` (duplicates dropped): **2** (tl001→tl014 莲师→涅·札那古玛惹, tl078→tl081 帕当巴→交敦)
- **Edges added: 106** (edges.jsonl: 3 → 109)
- Cross-column (inter-school) edges: **21**

## Per-column (from_school → to_school) breakdown

| count | from → to | note |
|---|---|---|
| 15 | sakya → sakya | |
| 12 | kagyu → kagyu | |
| 11 | geluk → geluk | Tsongkhapa cluster + dual Dalai / Panchen strands |
| 9 | jonang → jonang | |
| 8 | nyingma → nyingma | kama + terma + nyingtig |
| 7 | shangpa → shangpa | the 7-generation single line |
| 6 | bon → bon | |
| 5 | kadam → kadam | |
| 4 | zhije → zhije | |
| 4 | bodong → bodong | |
| 3 | zhalu → zhalu | |
| 1 | source → source | tl002 极喜金刚 → tl001 莲花生·无垢友 (within source column) |
| **12** | source → * | the Indian-origin cross-feeds into 9 schools (nyingma×3, kadam×2, sakya×1, kagyu×1, shangpa×1, zhije×1, jonang×1, bon×1 — plus 1 source-internal) |
| **9** | genuine cross-school | sakya↔nyingma×3 (Khyentse Wangpo Rimé hub), shangpa↔sakya×1, kagyu→jonang×1, zhije→jonang×1, kagyu→shangpa×1, jonang→shangpa×1, zhalu→geluk×1, zhalu→bodong×1 |

Cross-column summary: **21 edges cross a column boundary**; of those, 12 are feeds from the 源头 (source) column into the Tibetan schools, and 9 are genuine inter-Tibetan-school arrows.

## Known gaps / not-done

- **Page 1 overview, mid-band (900–1500 CE)** was examined only superficially. The mid-band at 150 dpi scaled across the full 6346 px width gave noisy readings in a first pass — several arrows reported (eg 切喀瓦 → 杜松虔巴, 卓弥译师 → 玛尔巴译师, 吉天颂恭 → 桑杰敦巴) could not be independently confirmed from the sub-page tiles (pages 2–4) and were **not** accepted as pixel-attested. If they are real they would only appear on page 1, not on the split sub-pages, so they are the main residual coverage gap. Next pass: crop page 1 at a higher zoom into 6–8 tiles.
- **Arrows crossing between the three sub-pages** (eg 仁达瓦 (tl051, sakya, page 2) → 宗喀巴 (tl106, geluk, page 4), a historically famous link) are only drawn on page 1 overview, which this run did not fully cover. Not added.
- **Edge arrows that enter/exit tiles** without a visible endpoint are logged in the per-tile scan text but not committed as edges — correct per the "both endpoints visible" rule.
- A handful of ambiguous reports about convergent arrows into 宗喀巴 and 蒋贡康楚 (the chart's two biggest nexus nodes) had an uncertain source — not committed.
- **Not touched**: `translations/`, `charter/`, `manifests/`, website repo.

## Validation (final)

- `edges.jsonl`: 3 before → 109 after.
- All `from`/`to` ids exist in `nodes.jsonl` (133 ids).
- No duplicate `(from, to)` pairs.
- Every line valid JSON.
- `kind ∈ {direct, skip}` for every edge.
- Existing 3 edges unchanged and in their original positions (never removed/edited).

## Follow-ups for a human reviewer (not blocking)

- The `source → nyingma/kadam/etc.` cross-column edges reflect how the chart draws the 源头 column as a stem feeding each school. If the schema prefers these modelled as intra-school, convert the 12 source-feed edges' kind or add a separate relation type.
- Consider deeper tile scans of page 1 to pick up the ~15–30 long inter-school arrows that only appear on the overview (mid-band 900–1500 CE, the Sakya↔Jonang bridge in 14th C, Kadam↔Kagyu bridges). Budget would be another ~10 image calls.
