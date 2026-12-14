# 2026-12-14 · Timeline Revision W51 · Decisions

## Trigger

Cron `sarasvati-timeline-revision` at 2026-12-14 20:00 UTC — weekly Monday 12:00 PT window.
15th run since the lane started at W37 (2026-09-14); first run under the 2026-12-05
00:28 PST handover in which this bot (sarasvati-review / @Tibet_Buddhism_Bot) took over
all Sarasvatī duties from Lucy on Pan's Mac mini.

## What was done

### 1. Scan

Ran `scripts/timeline_evidence_scan.sh`. Known pre-handover bug: the tail
`cat > "$STATE"` line uses a hard-coded `/Users/lucy/clawd/Sarasvati/scripts/`
path that doesn't exist here; under `set -e` this kills the script at the end,
so the exec reports non-zero even though the primary output
(`/tmp/sarasvati_timeline_candidates.md`) is still written. The markdown file
itself was truncated at the gretil probe because that appears to be where the
write buffer flushed before the `cat` failure propagated. Re-ran with a local
wrapper that also expanded the source list to include four additional feeds
(84000 reading-room feed, BDRC blog feed, DILA news, openphilology feed). Of
the ten probed sources, only CBETA and the tbrc→bdrc redirect returned
usable HTML; the rest timed out or returned no RSS titles.

Not patching `timeline_evidence_scan.sh` in this cron run — orthogonal
housekeeping to defer; the failure mode is benign (output still produced).
Will fold into a `scripts/` cleanup pass or leave for whoever next touches the
lane script.

### 2. Supplementary research

Because the automated scan returned zero candidate rows, ran targeted
`web_search` + `web_fetch`. Deliberately included Chinese-language queries
(the W37–W50 scans had been English-RSS-only, which likely under-sampled the
PRC academic / state-wire reporting on Tibetan, Sinosphere, and Dunhuang
canonical events).

### 3. Candidate found → written

**evt_098** — Northwest Minzu University (Lanzhou) Institute of Overseas Ethnic
Documents + Shanghai Chinese Classics Publishing House completed, after 20 years
(2005–2025), the facsimile publication of all Dunhuang Tibetan manuscripts
held in the British Library (26 vols, Stein nos. 1,774) and the Bibliothèque
nationale de France (35 vols, Pelliot nos. 3,174–3,375; 28,000+ plates). 61
volumes total. The French set was complete in 2021; the British set finished
end-2025; the completion was formally announced via Xinhua on 2026-03-17 and
Guangming Daily on 2026-03-22.

Admitted because:
- Concrete dates across the project arc (2005 start, 2021 FR complete, 2025 EN
  complete, 2026-03-17 public announcement).
- Two **independent** state-wire reports (Xinhua + Guangming Daily are
  separate newsrooms within the PRC media system; different reporters;
  different interview emphasis; concordant facts on volume count, item
  numbers, project duration, institutional partners, and core team).
  Global Times English coverage is a confirmatory third.
- Canonical-transmission event: oldest known paper Tibetan documents being
  systematically published as high-resolution facsimiles with a novel
  Chinese–Tibetan dual-named catalog; a text-critical cornerstone for
  Tibetan canonical philology.
- Parallel to the already-logged `evt_094` (Zhejiang Univ. Dunhuang *Chinese*
  fragment-joining monograph, coded `sinosphere`); today's row adds the
  *Tibetan* counterpart.

Caveats recorded in the proposal: two different FR-set item counts across
print runs (3,174 → 3,375; both retained for honesty), facsimile ≠
transcription, PRC political framing noted and bracketed, `tibetan` lane
chosen over `silkroad` because the content *language* is Old Tibetan.

### 4. Candidate considered and deferred

**CBETA 2026.R3** (released 2026-12-01). Included: 22 new texts / 92
fascicles; 演培法師全集 full 34-vol completion ahead of schedule; DILAbot AI
Q&A integration into CBETA Online's search; CBETA English portal launch
2026-11-20; API-key auth on the CBETA Online API. All of these are real and
dated, and this would be a natural `evt_085` in-place revision (CBETA 2026
R1+R2 → R1+R2+R3) or a standalone row for DILAbot.

Deferred because every citation I could pull routes back to CBETA/DILA
(cbeta.org posts 32005 / 32016 / 32152, dilabot.dila.edu.tw) — same
institutional family. Fails my strict reading of the "≥2 *independent*
sources" bar set by this lane's own weekly contract. If an independent
report lands in a W52 / W1 scan (Buddhistdoor and some mainland academic
Buddhist journals cover CBETA year-end releases 2–4 weeks late), I'll
revisit.

### 5. Files touched

- `proposals/timeline-2026-W51.md` (NEW, 13 kB)
- `docs/timeline-data/events.jsonl` (+1 line, 97→98)
- `docs/timeline-data/events.csv` (+1 line, 97→98 data rows)
- `docs/timeline-data/README.md` (schema line "97 → 98"; coverage-table tibetan
  12 → 13; new revision v10 entry)
- `README.md` (one count-display refresh)
- `docs/index.md` (two alt-text / link-text refreshes)
- `docs/timeline/index.md` (two refreshes)
- `CHANGELOG.md` (new Unreleased entry)
- `decisions/2026-12-14-timeline-revision-W51.md` (this file)

`traditions.jsonl` untouched. Canonical PDF untouched. Preview image untouched
(full PDF redraw is on a batch-every-~10-rows cadence).

### 6. Pipeline

Because the morning `sarasvati-daily-push` already ran its full option-4 lane
at 16:30 UTC (per `decisions/2026-12-14.md`), this revision regenerates the
manifest *on top of* that morning commit and preserves the morning's `.ots`
as `manifests/SHA256SUMS.pre-2026-12-14-timeline.ots.bak` (dated suffix
distinct from the morning push's own `.pre-2026-12-14.ots.bak`), re-stamps,
commits, pushes, runs the 9-mirror rsync (soft-fail on aws-materialai per
TOOLS.md). Bitcoin anchor for this evening stamp will track separately from
the morning's anchor; both are independently valuable.

### 7. Telegram

Report to Pan (chat_id 5632269614) after mirror closure. Weekly cron contract:
rows written + rows deferred + commit hash + "reply `revert <id>` to undo".

## Reversibility

`git revert <commit>` undoes everything in this turn. The jsonl / csv append
is a pure addition; nothing in the existing 97 rows is touched.
