# Timeline data · 世界佛典传承时序

Structured extraction of the **World Buddhist Canon Transmission Timeline** (八系并观 / Eight-system chronology), which underlies Sarasvatī's ROADMAP.

## Files

- `traditions.jsonl` — 8 traditions/branches
- `events.jsonl` — 101 canonical-transmission milestones
- `events.csv` — same, comma-separated

## Schema

**traditions.jsonl** (one JSON object per line):
```
{ "id": "tibetan", "zh": "藏传系", "en": "Tibetan, Mongolian, Manchu", "note": "西藏·蒙古·满洲" }
```

**events.jsonl**:
```
{
  "id":            "evt_027",
  "tradition":     "chinese",              // FK → traditions.id
  "period_zh":     "645–664年",
  "period_en":     "645–664",
  "title_zh":      "玄奘携归梵本六五七部·玄奘译场",
  "title_script":  "玄奘",                 // any indigenous / iconic script snippet
  "title_en":      "Xuanzang; 657 Sanskrit manuscripts to Chang'an"
}
```

## Coverage summary

| Tradition        | Events |
|------------------|-------:|
| india            | 8      |
| sanskrit         | 6      |
| pali             | 6      |
| seasia           | 9      |
| silkroad         | 6      |
| chinese          | 13     |
| sinosphere       | 9      |
| tibetan          | 15     |
| (multi-branch)   | 11     |

*(counts approximate; see `events.jsonl` for canonical source)*

## Source

Original graphic: `docs/Global-Buddhist-Canon-Transmission-Timeline.pdf` (bundled).

## License

CC BY-SA 4.0 (same as project). Attribution: "Sarasvatī project, timeline data v0.2."

## Uses

- Interactive web visualization (d3 / observable / vega)
- Filter/pivot for research
- Bind future translation projects to a specific timeline node
- Extend by adding rows; PRs welcome

## Revision history

### revision v13 · 2026-12-28 (W53 scheduled run)

Additive: `evt_101` appended from the weekly evidence proposal `proposals/timeline-2026-W53b-evt101.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Row: **84000 (Khyentse-incubated Tibetan canon translation nonprofit)** relaunches its public website in **May 2026** centred on two new open-access surfaces — the **Reading Room** (free unrestricted library of thousands of published Kangyur/Tengyur translations, organised by traditional categories and topic-searchable) and the **Scholar's Room** (research companion with multilingual resources, translation comparisons, textual variants) (`tibetan`). Each translated text embeds an interactive trilingual glossary (Buddhist terms × historical figures × places) surfacing contextual links on hover/click, driven by a custom knowledge database built by the 84000 translation + technology teams under director of technology Jeff Wallman. Reported alongside the relaunch: >50% of the Kangyur published, >80% translated, with Tengyur work underway. Executive director Huang Jing Rui frames the shift from 'how to translate' toward 'how to ensure translations are meaningfully available across many different languages, levels of familiarity, and modes of learning.' Sources (independent): *Lion's Roar* news coverage `2026-05-20` (independent English-language Buddhist press) + 84000 official long-form 'Inside 84000's Reading Room' by Jeff Wallman (`page_updated: 2026-05-21`) + the live `https://84000.co/reading-room` primary artefact. Transmission framing: an open-infrastructure transmission event, not a single-text translation — first public exposure of 84000's multilingual variant-comparison surface, and first full interactive integration of the trilingual glossary graph into every text in the library. The primary public gateway to the Tibetan Buddhist canon in English is meaningfully upgraded. Two candidates considered and deferred: (1) BDRC 25-year leadership transition (Gregory Forgues as Executive Director; Gedun Rabsal as Board President) — governance event, not a text-transmission event under the rubric (BDRC's 2026 transmission output Yigdzin 1 is already evt_100); (2) Toyo Bunko Manuscript Kanjur Database Oct–Dec 2026 academic symposia — surfaced as a lead but second independent dated source not isolated in this scan, defer to next week with a direct Toyo Bunko catalogue check. No revisions, no deletions. **Total after v13:** 101 events (was 100). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v12 · 2026-12-28 (W52 re-fire addendum)

Additive: `evt_100` appended from the weekly evidence proposal `proposals/timeline-2026-W53.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Row: Buddhist Digital Resource Center (BDRC) publicly launches **Yigdzin 1** — open-source vision-first Tibetan OCR model (Apache-2.0; 810M params derived from `PaddleOCR-VL-1.6`; `BDRC/tibetan-ocr` on Hugging Face) — via blog announcement on 2026-10-16 and a webinar hosted by CTO Élie Roux on 2026-10-28 (`tibetan`). First open model to simultaneously read dbu can + dbu med across modern print, woodblock pecha, and manuscript sources; median page CER ≈ 1.4% on a 1,070-page held-out benchmark; being applied at archive scale to BDRC's ~25M scanned pages. Developed by Élie Roux + Eric Werner + Sebastian Nehrdich, building on Dharmaduta + Asian Legacy Library + UC Berkeley + Palri Parkhang. Funded by the Khyentse Foundation under the "BDRC Etext Corpus" grant (initiative announced on the BDRC blog 2026-02-28; grant executed from December 2025). Sources (6 independent): BDRC launch blog 2026-10-16 + BDRC initiative blog 2026-02-28 + Hugging Face model card `BDRC/tibetan-ocr` + Hugging Face dataset `BDRC/tibetan-ocr-benchmark` + GitHub `buda-base/tibetan-ocr-app` + live inference endpoint ocr.bdrc.io. Transmission framing: this is a same-class event to evt_099's TibSchol HTR release but at corpus-production scale rather than research-grade — TibSchol unlocked two specific pre-15th-c. scholastic hands; Yigdzin 1 unlocks the general Tibetan pecha layout at BDRC archive scale, and directly feeds the Khyentse-funded open Buddhist AI dataset initiative. Two candidates considered and deferred: (1) 84000's "80% translated, 50% published" cumulative progress-statement — not a dated single event; 84000 as an institution already covered via evt_079 + evt_083; (2) Gandhari Manuscript Project (Sydney + Islamabad Museum) — ongoing conservation + imaging phase without a specific 2026 publication milestone. No revisions, no deletions. **Total after v12:** 100 events (was 99). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v11 · 2026-12-21

Additive: `evt_099` appended from the weekly evidence proposal `proposals/timeline-2026-W52.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Row: ERC-funded **TibSchol project** ("The Dawn of Tibetan Buddhist Scholasticism, 11th–13th c.") at the Institute for the Cultural and Intellectual History of Asia (IKGA), Austrian Academy of Sciences (ÖAW), PI Pascale Hugon, **concluded its 5-year run on 30 June 2026** (`tibetan`). Deliverables: (1) open-access critical editions of early Tibetan scholastic texts deposited in `epub.oeaw` + Zenodo; (2) TEI/XML digital library (`github.com/ERC-TibSchol/TibSchol-TEI-Library`) of newly surfaced manuscript materials from the Drepung Nechu temple collection; (3) **first public release of HTR ground-truth datasets for pre-15th-c. Tibetan manuscript scripts `'bru tsha` and `dpe tshugs`** — a public-infrastructure milestone for automated transcription of early Tibetan manuscripts; (4) APIS prosopographical database of 11th–13th c. gSang phu Ne'u thog + related monastic networks. Focal figures: Phya pa Chos kyi seng ge (1109–1169) + Sa skya Paṇḍita (1182–1251). Sources (5+ independent): ÖAW IKGA project page + ÖAW ACDH DH-infrastructure record + ERC-TibSchol GitHub + FWF Research Radar grant record (10.55776/P23422) + ÖAW publications index + Zenodo community deposits. One candidate considered and deferred: 84000 November 2026 batch (7 short dhāraṇīs/ritual manuals bringing published total to 629 Toh) — in-the-noise relative to evt_079 + evt_083 which already cover 84000 as an institution (including the 100,000-line *Prajñāpāramitā* completion). Lotus Sutra IDP project (BL, 793 scrolls, 17,000 images) also considered — concluded Dec 2022, out of scope for a 2026 weekly-fresh lane. No revisions, no deletions. **Total after v11:** 99 events (was 98). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v10 · 2026-12-14

Additive: `evt_098` appended from the weekly evidence proposal `proposals/timeline-2026-W51.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Row: Northwest Minzu University (Lanzhou) + Shanghai Chinese Classics Publishing House complete 20-year publication (2005–2025) of the Dunhuang Tibetan Manuscripts held in London (British Library, 26 vols, Stein nos. 1774) + Paris (BnF, 35 vols, Pelliot nos. 3,174–3,375; 28,000+ facsimile images) — 61 vols total; 7th–11th c. Tubo-period original paper mss. (`tibetan`). French set complete 2021, British set complete end-2025, public announcement via Xinhua 2026-03-17 + Guangming Daily 2026-03-22 (2+ independent sources). Why not sooner: project predates the W37 (2026-09-13) weekly scan start; gap-closed by today's Chinese-wire `web_search`. One additional candidate (CBETA 2026.R3 on 2026-12-01) considered and deferred: all citations trace to CBETA/DILA (same institutional family) — fails the ≥2-independent-source bar; may revisit on W52/W1 if Buddhistdoor or an independent Chinese academic journal reports. No revisions, no deletions. **Total after v10:** 98 events (was 97). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v9 · 2026-11-16

Additive: `evt_096` + `evt_097` appended from the weekly evidence proposal `proposals/timeline-2026-W47.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Rows: NLM (Bethesda) first digitized batch of 7 Sri Lankan palm-leaf manuscripts incl. MS S2 (Bhūridatta + Vidhura jātakas in Sinhalese) public-release 12 Nov 2026 (`pali`); DIRI (New Zealand) 24 Aug 2026 publication of the Wat Buranārām (Nakhon Si Thammarat, Thailand) palm-leaf Tipiṭaka inventory: 92 bundles / 574 items / 1,003 fascicles / 556 digitized, Khom-script Pāli + Pāli-Thai, Ayutthaya + early Rattanakosin period, ISBN 978-1-7385960-0-3 (`seasia`). No revisions, no deletions. **Total after v9:** 97 events (was 95). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v8 · 2026-11-09

Mixed: 1 new event + 1 in-place revision from `proposals/timeline-2026-W46.md`, written directly under Pan's 2026-09-21 auto-approve instruction. **New:** `evt_095` Myanmar Government Chaṭṭha Saṅgāyana Tipiṭaka + Aṭṭhakathā donation to Buddhist Archives of Luang Prabang, Lao PDR (31 Jul 2026; `seasia`) — 2 independent sources (Myanmar MOFA + Global New Light of Myanmar). **Revised in place:** `evt_085` CBETA 2026 R1 → CBETA 2026 R1 + R2 (full calendar-year 2026 coverage; R2 shipped 2026-08-31 adds 17 texts / 104 fascicles + 188-text human-verified new-style punctuation; corpus now 4,899 / 22,150 / 228M chars). Old `evt_085` title_zh = "CBETA 2026 R1 · 新增 15 部（82 卷）·《演培法师全集》上线"; old title_script = "電子佛典 2026 R1"; old title_en = "CBETA 2026 R1 — 15 texts (82 fascicles) added; Yinpei collected works" (full old values recorded in `CHANGELOG.md` and the proposal). No deletions. **Total after v8:** 95 events (was 94). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v7 · 2026-11-02

Additive: `evt_092`–`evt_094` appended from the weekly evidence proposal `proposals/timeline-2026-W45.md`, written directly under Pan's 2026-09-21 auto-approve instruction. Rows: NMK Dunhuang scrolls first-public-display 23 Oct 2026 (`sinosphere`); Thailand royal-patronage English Tipiṭaka 45-vol project (`pali`, 2022–); Zhejiang Univ. Dunhuang fragment-joining monograph (`sinosphere`, 2006–2025). No revisions, no deletions. **Total after v7:** 94 events (was 91). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v6 · 2026-10-26

Additive: `evt_091` appended from the weekly evidence proposal `proposals/timeline-2026-W44.md`, written directly under Pan's 2026-09-21 auto-approve instruction (SAMHiTA Project · Gangaramaya Temple, Colombo — 100 Buddhist palm-leaf manuscripts, launch 2026-10-23, target end-Nov 2026; `pali`). No revisions, no deletions. **Total after v6:** 91 events (was 90). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v2 · 2026-08-29

Full audit of `events.jsonl` against the canonical source PDF
`docs/Global-Buddhist-Canon-Transmission-Timeline.pdf`
(SHA-256: `e97ba4d82ad2abd7e6640b17ae58f4de2a50d8bc4b0ca31553d09b05c68c6cca`).

Summary:

- **+2 新增 (MISSING → added)**
  - `evt_081` — 霍奇森搜集尼泊尔梵本 (Brian H. Hodgson, 1824–1845, sanskrit column). Was absent from v1.
  - `evt_082` — 玄奘携归梵本六五七部 (657 Sanskrit manuscripts, 645–664, sanskrit column). PDF splits this from Xuanzang's Chang'an bureau (`evt_026`, chinese column). v1 had collapsed both PDF cells into a single chinese-column event.
- **~50 修正 (DIVERGENT → fixed)** — period_zh / period_en / tradition realigned to the PDF's row-header time band and column tradition. Notable tradition shifts:
  - `evt_014` Bower Manuscript: `silkroad` → `sanskrit` (PDF places it in the 梵文写本系 column)
  - `evt_022` Polonnaruwa / Parākramabāhu: `seasia` → `pali` (PDF places it in the 巴利·斯里兰卡 column)
  - `evt_069` SuttaCentral: `pali` → `seasia` (PDF places it in the 南传东南亚 column)
  - Dozens of period bands realigned to the PDF's row headings (e.g. 8–12世纪 → 8世纪 for Vikramaśīla; 12世纪 → 1203年 for Vikramaśīla-destroyed; etc.). Where an event carried a precise sub-year, that year is preserved in `title_zh` inside parentheses.
- **0 删除** — every v1 row maps to a PDF cell; nothing dropped.
- **Total after v2:** 82 events (was 80).

### revision v5 · 2026-10-19

Additive: `evt_090` appended from the weekly evidence proposal `proposals/timeline-2026-W43.md`, written directly under Pan's 2026-09-21 auto-approve instruction (Haeinsa 藏經都監 re-carving of the Tripiṭaka Koreana, 告佛式 2026-10-29, 80,000+ blocks over 5–10 years; `sinosphere`). No revisions, no deletions. **Total after v5:** 90 events (was 89). Data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v4 · 2026-10-05

Additive: `evt_088`–`evt_089` appended from the weekly evidence proposal `proposals/timeline-2026-W41.md`, written directly under Pan's 2026-09-21 auto-approve instruction (Islamabad Museum Gāndhārī collection 2022– · Khyentse Foundation Kumarajiva Project 2019–). No revisions, no deletions. **Total after v4:** 89 events (was 87). Both rows are data-only until the canonical PDF / preview image is redrawn. Reversible by `git revert`.

### revision v3 · 2026-09-21

Additive: `evt_083`–`evt_087` appended from the approved weekly evidence proposals `proposals/timeline-2026-W37.md` (84000 Śatasāhasrikā 2026 · BMSC V Bhaiṣajyavastu 2025 · CBETA 2026 R1) and `proposals/timeline-2026-W39.md` (STTAR 2004– · Thai royal English Tipiṭaka 2019–). No revisions, no deletions. **Total after v3:** 87 events (was 82). These five rows are *not yet* in the canonical PDF / preview image; they are data-only until the graphic is redrawn.

### revision v1 · 2026-08-28

Initial extraction from the source PDF — 80 events across 8 traditions.

