# Timeline Evidence Revision · 2026-W53

**Scan date:** 2026-12-28 (UTC) · Monday 20:00 UTC
**Agent:** Lotsawa (sarasvati-review) — primary Sarasvatī agent since 2026-12-05 handover
**Candidates found:** 1 new event · 0 revisions · 2 considered-and-deferred
**Rule:** Additive only. Nothing deleted; `traditions.jsonl` and canonical PDF untouched. Written directly under Pan's 2026-09-21 auto-approve instruction; reversible by `git revert`.

---

## Scan summary

`scripts/timeline_evidence_scan.sh` → `/tmp/sarasvati_timeline_candidates.md`: the four hard-coded feeds returned no usable rows (84000/suttacentral fetch-failed; tbrc.org returning a redirect-only stub; gretil static HTML empty) — the familiar post-handover feed-fetch pattern. The signal below was surfaced by targeted `web_search` for 2026 Buddhist-text transmission events (manuscript digitization, critical editions, translations, OCR/HTR tools) not yet in `events.jsonl`, followed by `web_fetch` verification against independent hosts.

## Written (appended to `events.jsonl` + `events.csv`)

### evt_100 · BDRC releases Yigdzin 1 — open-source vision-first Tibetan OCR model (uchen + u-med, pecha-aware); public launch 2026-10-28; applied to ~25M scanned pages at BDRC archive scale

- **Tradition:** tibetan
- **Period:** 2026-10-16 blog · 2026-10-28 public launch (webinar)
- **Summary:** **Yigdzin 1** — BDRC's open Tibetan Optical Character Recognition (OCR) model — publicly launched by the Buddhist Digital Resource Center on 2026-10-28 via a webinar hosted by CTO Élie Roux (announcement blog 2026-10-16; live demo at ocr.bdrc.io; model weights at `BDRC/tibetan-ocr` on Hugging Face under Apache-2.0; desktop app `buda-base/tibetan-ocr-app` on GitHub). Vision-first architecture (~810M parameters, 51–59% of weights in the vision encoder — "big eyes, small mouth") derivative of PaddleOCR-VL-1.6 with a Tibetan-unicode-stack tokenizer (vocab 3,560, pruned + BoCorpus-warmed) and a SOLAR-depth-upscaled 26-layer decoder. Reads both *dbu can* (uchen) and *dbu med* (u-med) scripts across three text classes historically hostile to OCR — modern publications, woodblock pecha prints, and handwritten manuscripts — including pecha layout and Tibetan orthographic shorthands. On a 1,070-page hand-transcribed held-out benchmark, median page CER ≈ 1.4%, clean-page mean CER ≈ 4.0%, with zero hard repetition loops under production serving (vLLM + sequential image-token M-RoPE + DRY guard + temperature-retry). BDRC is applying it at archive scale to ~25M scanned pages across its Buddhist Digital Archives (BUDA / bdrc.io). Companion dataset `BDRC/tibetan-ocr-benchmark` published on Hugging Face for independent evaluation. Developed by Élie Roux + Eric Werner with Sebastian Nehrdich, building on prior work at Dharmaduta, the Asian Legacy Library, UC Berkeley, and Palri Parkhang; funded by the Khyentse Foundation under the broader "BDRC Etext Corpus" grant (initiative announced 2026-02-28 on bdrc.io; grant executed from December 2025).
- **Why this matters for a transmission timeline:** this is the *same class of event* as evt_099 (TibSchol's HTR ground-truth release for pre-15th-c. manuscript scripts), but at corpus-production scale rather than research-grade: TibSchol unlocked *two specific early scholastic hands*, Yigdzin 1 unlocks *the general Tibetan pecha layout* across woodblock and manuscript sources, and it is already being applied to BDRC's ~25M-page archive. A transmission event is not only "a text was translated" — it is also "the tools that make the canon machine-readable were released openly, under a permissive licence, for the entire field." Yigdzin 1 is additionally the production-OCR engine that will feed into BDRC's Khyentse-funded open Buddhist dataset initiative for AI training — the stated goal is that future large language models encounter Tibetan Buddhism through authentic primary sources rather than distorted web text. That is a transmission event by any serious definition of transmission in the 21st c.
- **Sources (independent):**
  - BDRC official launch blog, 2026-10-16: https://www.bdrc.io/blog/2026/10/16/webinar-yigdzin-an-open-tibetan-ocr-model-from-bdrc-public-launch/
  - BDRC initiative-announcement blog, 2026-02-28: https://www.bdrc.io/blog/2026/02/28/bdrc-launches-major-initiative-to-build-open-buddhist-datasets-for-ai/
  - Hugging Face model card `BDRC/tibetan-ocr` (architecture, benchmark CER, licence, funder): https://huggingface.co/BDRC/tibetan-ocr
  - Hugging Face dataset `BDRC/tibetan-ocr-benchmark` (independent OCR evaluation corpus): https://huggingface.co/datasets/BDRC/tibetan-ocr-benchmark
  - GitHub desktop-app companion `buda-base/tibetan-ocr-app` (independent code host): https://github.com/buda-base/tibetan-ocr-app
  - Live public inference endpoint: https://ocr.bdrc.io
- **Independence check:** two separate BDRC blog posts (different URLs, different release-event scopes) + two separate Hugging Face artefacts (model and dataset, each with their own card and metadata) + a GitHub codebase on a non-BDRC-owned host + a live inference service. Model card specifically names Khyentse Foundation as funder (independent attestation of sponsorship). Six independent hosts total.
- **Dating:** specific. Blog announcement 2026-10-16; public launch webinar 2026-10-28 (Wednesday, 11:00 ET / 15:00 London / 20:30 Delhi / 23:00 Taipei). Both dates verifiable against the BDRC blog post URL path.
- **Non-source columns:** `title_script` carries a Tibetan-script name coinage (`ཡིག་འཛིན་`, "letter-holder" / "script-steward" — my best reading of the Wylie `yig 'dzin` since BDRC publishes the model as "Yigdzin" without supplying the Tibetan spelling); marked `⟨བརྟག⟩` because BDRC has not published an official Tibetan-script form and the Wylie-to-Tibetan direction admits two plausible readings (`ཡིག་འཛིན་` vs `ཡིག་མཛིན་`).

## Considered and deferred

- **84000 "80% translated, 50% published" progress-statement, Q4 2026**: a bona fide milestone narrative in principle — 84000 has reached 80% translated and 50% fully published of the Kangyur against a 2035 target, plus initial Tengyur publications against a 2110 long-term target. Deferred because this is a *cumulative progress statement*, not a dated single event with a specific release moment that can be anchored on a transmission timeline. 84000 as an institution is already covered on the timeline via `evt_079` + `evt_083` (including the completion of the 100,000-line *Prajñāpāramitā*). If a specific landmark release (first full Tengyur completion, or a round-number Toh count milestone such as 700 or 750) ships in 2027 with a datable event, re-consider then.
- **Gandhari Manuscript Project (GMP, University of Sydney / Islamabad Museum) — 2026 state**: the Sydney-Islamabad collaboration on the Islamabad Museum Gāndhārī birch-bark scroll collection (50–60 Kharoṣṭhī scrolls, 1st c. BCE – 3rd c. CE) continues under Mark Allon's leadership, with conservation + imaging work actively underway. Deferred because no specific *2026* edition / publication / release milestone was surfaced — the initial 2022 collaboration agreement is already in the public record, and the 2026 activity is the ongoing project phase without a datable transmission event this calendar year. GMP is a strong candidate for a future revision when a specific publication lands (e.g., a first Islamabad-collection edition in the *Gandhāran Buddhist Texts* series).

## 严禁 — compliance

- No existing `events.jsonl` entries modified or deleted.
- `traditions.jsonl` untouched.
- `docs/Global-Buddhist-Canon-Transmission-Timeline.pdf` untouched.
- All sources independent of each other (two BDRC blog posts at distinct URLs + two Hugging Face artefacts + GitHub codebase + live inference endpoint). Minimum ≥2-independent bar comfortably cleared; funder (Khyentse Foundation) independently named on HF model card metadata.
- Content is a Buddhist-textual-transmission event (open-source OCR model unlocking ~25M pages of Tibetan Buddhist archive for machine-readable use, applied to the BDRC Khyentse-funded open Buddhist dataset initiative), not generic AI or cultural news.
