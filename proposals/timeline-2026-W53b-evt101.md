# Timeline Evidence Revision · 2026-W53 (part B · evt_101)

**Scan date:** 2026-12-28 (UTC) · Monday 20:41 UTC
**Agent:** Lotsawa (sarasvati-review) — primary Sarasvatī agent since 2026-12-05 handover
**Candidates found:** 1 new event · 0 revisions · 2 considered-and-deferred
**Relationship to earlier W53 proposal:** `proposals/timeline-2026-W53.md` was the same-day v12 re-fire addendum (evt_100 · BDRC Yigdzin 1). This part B file is the full W53-slot scheduled catch-up (v13 · evt_101) and is independent; it does not supersede or contest evt_100.
**Rule:** Additive only. Nothing deleted; `traditions.jsonl` and canonical PDF untouched. Written directly under Pan's 2026-09-21 auto-approve instruction; reversible by `git revert`.

---

## Scan summary

`scripts/timeline_evidence_scan.sh` → `/tmp/sarasvati_timeline_candidates.md`: four of six feeds dead (84000.co/feed, suttacentral.net/rss.xml, idp.bl.uk/news.a4d silently empty; tbrc.org redirected; gretil static HTML; only cbetaonline returned a usable page body). Noise-floor week via the hard-coded feed list. All candidates below were surfaced by targeted `web_search` for 2026 Buddhist textual-transmission events not yet represented in `events.jsonl`.

## Written (appended to `events.jsonl` + `events.csv`)

### evt_101 · 84000 Reading Room + Scholar's Room — redesigned open-access platform for the Tibetan Buddhist canon (May 2026)

- **Tradition:** tibetan
- **Period:** 2026-05 (Reading Room relaunch · Lion's Roar coverage 2026-05-20; 84000 companion post page-updated 2026-05-21)
- **Summary:** 84000 — the Khyentse-Foundation-incubated nonprofit translating the Kangyur + Tengyur into English and other modern languages — relaunched its website in May 2026, centred on two new open-access surfaces: (1) the **Reading Room**, a free unrestricted library of thousands of canonical translations organised by traditional categories and topic-searchable, pitched at first-time readers through advanced scholars; and (2) the **Scholar's Room**, a research companion offering multilingual resources, translation comparisons, and textual variants. The relaunch coincides with the organisation's published milestones: >50% of the Kangyur published and >80% translated, with Tengyur work underway. A multi-layered trilingual glossary — now linked directly into each translated text — surfaces Buddhist technical terms, historical figures, and geographic references on hover/click, driven by a custom knowledge database built by the 84000 translation + technology teams (director of technology Jeff Wallman). Executive director Huang Jing Rui frames the shift from "how to translate" toward "how to make translations meaningfully available across languages, levels of familiarity, and modes of learning."
- **Why this matters for a transmission timeline:** this is an open-infrastructure transmission event, not a single-text translation. The redesign is the first time 84000 exposes multilingual textual-variant comparison to the public in a scholar-facing surface, and the first time the trilingual glossary graph is fully interactive. Canon transmission increasingly happens through platforms, not just texts; this upgrades the primary public gateway for the Tibetan canon in English. A twin-event with evt_100 (BDRC Yigdzin 1 open-source Tibetan OCR, same W53): evt_100 opens the archive to *machine reading* at ~25M-page scale; evt_101 opens the resulting corpus to *human reading* with scholar-grade tooling. The two together mark a W53 double-upgrade of the open infrastructure around the Tibetan canon.
- **Sources (independent):**
  - Lion's Roar news coverage (independent English-language Buddhist press): https://www.lionsroar.com/84000-opens-new-gateway-to-the-tibetan-buddhist-canon/ (`datePublished: 2026-05-20T13:48:29+00:00`)
  - 84000 official in-house article "Inside 84000's Reading Room: Ancient Buddhist Texts in a Digital Age" by Jeff Wallman: https://84000.co/post/wisdom-at-your-fingertips (`page_updated: 2026-05-21`)
  - 84000 live Reading Room surface (primary artefact): https://84000.co/reading-room (reachable from this host; `<title>84000: Reading Room</title>`)
- **Dating:** month-specific (2026-05, two independent dated references within 24 h of each other).
- **Non-source columns:** `title_script` = `⟨བརྟག⟩` placeholder — no official Tibetan-script name for the Reading Room / Scholar's Room; awaiting any future 84000 Tibetan-language rebrand before promoting beyond `⟨བརྟག⟩`.

## Considered and deferred

- **BDRC 25-year leadership transition (Gregory Forgues as Executive Director; Gedun Rabsal as Board President, 2026).** Governance / organisational event, not a text-transmission event under the rubric (写本、校订、译本、刻经、数字化). BDRC's actual 2026 transmission output (Yigdzin 1 open-source Tibetan OCR, evt_100) is already on the timeline.
- **Toyo Bunko Manuscript Kanjur Database academic symposia (Oct–Dec 2026).** Surfaced as a lead by a general-purpose web_search summary but I could not isolate a specific 2026 publication or symposium date from a second independent source without heavier digging. Defer to W1 with a direct Toyo Bunko catalogue check.

## 严禁 — compliance

- No existing `events.jsonl` entries modified or deleted.
- `traditions.jsonl` untouched.
- `docs/Global-Buddhist-Canon-Transmission-Timeline.pdf` untouched.
- Two independent sources (Lion's Roar news + 84000 primary host + live primary artefact).
- Content is a Buddhist-textual-transmission event (open-access redesigned canonical reading platform + trilingual glossary + variant comparison), not generic cultural news.
