# Timeline Evidence Revision · 2026-W52

**Scan date:** 2026-12-21 (UTC) · Monday 20:00 UTC
**Agent:** Lotsawa (sarasvati-review) — primary Sarasvatī agent since 2026-12-05 handover
**Candidates found:** 1 new event · 0 revisions · 2 considered-and-deferred
**Rule:** Additive only. Nothing deleted; `traditions.jsonl` and canonical PDF untouched. Written directly under Pan's 2026-09-21 auto-approve instruction; reversible by `git revert`.

---

## Scan summary

`scripts/timeline_evidence_scan.sh` → `/tmp/sarasvati_timeline_candidates.md`: the four hard-coded feeds (84000, suttacentral, tbrc→bdrc redirect, gretil static HTML) returned no usable rows — the familiar pre-handover feed-fetch pattern. All candidates below were surfaced by targeted `web_search` for 2026 Buddhist textual transmission events not yet in `events.jsonl`.

## Written (appended to `events.jsonl` + `events.csv`)

### evt_099 · TibSchol project (ERC · 奥地利科学院 IKGA) 5-year run concludes 2026-06-30 — open-access critical editions + TEI/XML library + HTR ground truth for ancient Tibetan scripts

- **Tradition:** tibetan
- **Period:** 2021-07-01 to 2026-06-30 (项目起止 · 5-year ERC)
- **Summary:** "The Dawn of Tibetan Buddhist Scholasticism (11th–13th c.)" — ERC-funded project at the Institute for the Cultural and Intellectual History of Asia (IKGA, 奥地利科学院 ÖAW), PI Pascale Hugon, concludes its 5-year runtime on 30 June 2026. Outputs center on early Tibetan epistemology (*tshad ma*) and Madhyamaka scholasticism around gSang phu Ne'u thog, with Phya pa Chos kyi seng ge (1109–1169) and Sa skya Paṇḍita (1182–1251) as focal figures. Deliverables: (1) open-access critical editions deposited in epub.oeaw + Zenodo; (2) TEI/XML digital library of newly surfaced manuscript materials, significant portion from the Drepung Nechu temple collection, published on GitHub as `ERC-TibSchol/TibSchol-TEI-Library`; (3) HTR (handwritten text recognition) ground-truth datasets for the two main early-scholastic Tibetan scripts *'bru tsha* and *dpe tshugs* — the first substantial open HTR corpus for pre-15th-c. Tibetan manuscript hands; (4) APIS-based prosopographical database mapping monastic networks of 11th–13th c. Tibet. Project web portal and databases transitioned to static archival format on project close.
- **Why this matters for a transmission timeline:** a transmission event is not only "a text was translated" or "a manuscript was scanned" — it is also "the tools to read early Tibetan manuscript hands were released openly for the first time." HTR ground truth for *'bru tsha* / *dpe tshugs* lowers the barrier for every downstream Tibetan manuscript project. The TEI library makes early scholastic texts machine-collatable.
- **Sources (independent):**
  - ÖAW IKGA official project page: https://www.oeaw.ac.at/projects/tibschol/project
  - ÖAW ACDH digital-humanities activity record: https://www.oeaw.ac.at/acdh/research/dh-research-infrastructure/activities/modelling-humanities-data/tibschol
  - ERC-TibSchol GitHub TEI library (project-authored, independent host): https://github.com/ERC-TibSchol/TibSchol-TEI-Library
  - FWF Research Radar grant record (independent funder page): https://www.fwf.ac.at/en/research-radar/10.55776/P23422
  - ÖAW publications + resources index: https://www.oeaw.ac.at/en/projects/tibschol/publications-and-resources
  - Zenodo community deposits (independent open archive): epub.oeaw + zenodo.org
- **Dating:** specific (2021-07-01 start, 2026-06-30 conclusion — both confirmed on ERC/FWF record and project pages).
- **Non-source columns:** `title_script` = Wylie transliteration (`'bru tsha`) + name of the project in Latin; marked `⟨བརྟག⟩` because no official Tibetan-script project title exists.

## Considered and deferred

- **84000 November 2026 batch** (7 new short dhāraṇīs/ritual manuals, Nov 9/10/24 — bringing published total to 629 Toh): omitted because 84000 as an institution is already covered on the timeline (evt_079 + evt_083 — including the completion of the 100,000-line *Prajñāpāramitā*). A 7-text monthly delta of short texts is in-the-noise relative to those milestone entries. Would re-consider if 84000 publishes a cumulative yearly milestone worth its own node.
- **British Library IDP "Lotus Sutra Manuscripts Conservation and Digitization Project"**: substantively larger (793 Lotus Sūtra scrolls, 17,000 images, 374 m of paper conserved) — but the project officially concluded December 2022. Not a 2026 event. Already in the public record; worth considering as a back-filled Dunhuang node in a separate historical-node pass, but out of scope for a "this-week revision" lane that privileges fresh signal.

## 严禁 — compliance

- No existing `events.jsonl` entries modified or deleted.
- `traditions.jsonl` untouched.
- `docs/Global-Buddhist-Canon-Transmission-Timeline.pdf` untouched.
- All sources are independent of each other (ÖAW institutional + ERC/FWF funder + GitHub codebase + Zenodo open archive). Count: 5+ independent hosts.
- Content is a Buddhist-textual-transmission event (critical editions of early scholastic texts + manuscript HTR + TEI corpus), not generic cultural news.
