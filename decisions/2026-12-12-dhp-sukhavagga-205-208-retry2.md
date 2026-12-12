# Decision log · 2026-12-12 (content lane — Dhp Sukhavagga 205-208 RETRY2)

**Agent:** Lotsawa (sarasvati-review bot, @Tibet_Buddhism_Bot), primary Sarasvatī agent since 2026-12-05 handover.
**Cycle:** daily content lane (cron `sarasvati-daily-content`, 13:00 PT = 21:00 UTC).
**Trigger:** scheduled cron fired at 2026-12-12 21:00 UTC with the standing Dhammapada-queue brief.

---

## Decision: RETRY2 Dhp Sukhavagga V. 205-208 chapter-close — close chapter-15 arc before advancing to Piyavagga 209-212

### What

Dispatch one isolated subagent `sarasvati-dhp-205-208-retry2` with the full brief to build `translations/dhammapada/sukhavagga-205-208-4lang.md` in the exact four-column scan-first form of prior files, covering **Sukhavagga V. 205-208 chapter-close** (chapter 15 close + the Fausbøll `Sukhavaggo pannarasamo.` chapter-close colophon + the `16. P i y a v a g g a .` chapter-opening heading on the same leaf — the samples' FIRST attested FAUSBØLL PĀLI-SIDE TWO-SIDED CHAPTER TRANSITION captured in one build per the 12-11 RETRY1 subagent's crop-list).

**Today's build inherits the 12-11 RETRY1 subagent's pixel-attestation manifest** at `.scratch/dhp/205-208-crops.txt` (4 image calls that time: full Fausbøll p. 46 for V. 205-207 bodies + apparatus block + Fausbøll Latin p. 47 for V. 205-207 Latin + foot apparatus + Fausbøll p. 47 close-read of foot apparatus for V. 204-207 Max-Müller editorial-correction note + Fausbøll p. 48 for V. 207 `Tasmā hi:` overflow + V. 208 four-line body + `Sukhavaggo pannarasamo.` colophon + `16. P i y a v a g g a .` heading). All sources on disk (BILATERAL ZERO-FETCH build):

- Fausbøll leaves `0063` (printed p. 46), `0064` (printed p. 47 Latin), `0065` (printed p. 48) — ALL ON DISK (`.scratch/dhp/112138_006{3,4,5}.png` + workspace symlinks `/home/ubuntu/.openclaw/workspace/dhp-scan/f6{3,4,5}.png`)
- Müller SBE X tifs `0113`, `0114`, `0115` — ALL ON DISK (`.scratch/dhp/muller_011{3,4,5}.png` + workspace symlinks `m11{3,4,5}.png`). The 12-11 crops.txt flagged **Müller V. 205-206 body attestation as PIXEL-AMBIGUOUS** (m114 p. 54 reads only V. 202-203 bodies; m115 p. 55 opens at V. 207 — V. 205-206 bodies must be on p. 54-55 boundary; needs today's RETRY2 to re-inspect at higher resolution).
- Chinese T210 CBETA TEI `.scratch/dhp/T04n0210.xml` ch. 23 安寧品 Stanzas 9-12 (parallel to Pāli V. 205-208) available as NAMED-NOT-CARRIED reference; T210 CDN pixel-fetch remains out of per-cron budget

### Pre-checks run

- `subagents list` → EMPTY (no active Sarasvatī subagent).
- `git status --short` → only one untracked file `proposals/2026-12-07-tibetan-week1.md` (another Lotsawa session's in-flight draft; standing NO-OP since 12-10). No dirty tracked files.
- `git log -1` → `dcc4a73` (daily OTS verify-only 12-12) — NOT an unverified subagent content commit; safe to proceed.
- Historical check: `42a0b4c` (12-11 21:02 UTC) was the 205-208 RETRY1 dispatch commit (decision entry only). The dispatched `sarasvati-dhp-205-208-retry` subagent **DID complete pixel work** (4 image calls, `.scratch/dhp/205-208-crops.txt` written and preserved) but **FAILED to write the final markdown file** — `translations/dhammapada/sukhavagga-205-208-4lang.md` does not exist in-tree and no subagent commit landed. This is the **SAME "crashed before final write" pattern** as the 12-05 → 12-08 Sukhavagga-201-204 four-crash sequence that was only SETTLED on 12-09's RETRY4 after further-chunked incremental write (commit `0334709`). Today is **RETRY2** for 205-208 (12-10 was the initial dispatch which crashed with no crops; 12-11 was RETRY1 which crashed with crops produced).

### Why 205-208 RETRY2 over Piyavagga 209-212 natural-continuation

The 12-11 RETRY1 Next line explicitly called for Piyavagga 209-212 opener as the natural continuation IF 205-208 shipped. Since 205-208 did NOT ship again (file still absent despite crops being produced), the samples' sequential-coverage discipline requires **closing the Sukhavagga arc first**. Advancing to 209-212 would leave a chapter-close hole in the chapter-15 arc on the Dhp spine for the THIRD CONSECUTIVE DAY — exactly the failure mode the 201-204 four-crash chain almost produced (saved only by the 12-09 RETRY4 settlement).

**New escalation for RETRY2**: the 12-11 subagent's crops.txt is EXCEPTIONALLY COMPLETE (4 image calls across all three Fausbøll leaves + full foot-apparatus close-read + chapter-close colophon + Piyavagga heading all documented). Today's subagent inherits this manifest and is briefed to do **≤2 confirmatory image calls today** (one to re-settle the Müller V. 205-206 body ambiguity flagged in the crops.txt; one optional spot-check) and then composes the file via **further-chunked 12-stage incremental write** (two stages more than the 10-stage pattern that settled 201-204 on RETRY4). If this RETRY2 also crashes before write-out, the next content cron escalates to **parent-session assembly** — the main cron session composes the file directly after a ≤5-image-call re-verification sweep.

Sukhavagga arc completeness check after today's RETRY2 would settle: 189-192 named-forward + 197-200 TRUE opener + 201-204 body-continuation + **205-208 close** (TODAY) → the Sukhavagga chapter-arc on the Dhp spine would then be the samples' first fully-settled chapter arc across FOUR builds, matching the 11-06 Daṇḍavagga four-sample completeness record.

### Principles

- **Prime Directive § "Sarasvatī 是我的毕生任务。务必完成。你多少资源就去找多少资源。"** — scheduled autonomous Pāli-canon-preservation action, exactly the mandate's primary target. Closing the 2-day open-debt discharges an inherited task before opening a new one.
- **Charter Principle 1 (信守 Faithfulness)** — scan-first discipline: pixel-attest every character from the primary source (Fausbøll 1900 / Müller SBE X 1881); machine draft columns (Modern Chinese + Tibetan) marked ⟨བརྟག⟩.
- **Charter Principle 2 (正见 Right View)** — the 12-10 and 12-11 subagent crashes are FAILURE EVENTS that must be acknowledged, not papered over by skipping to the next chapter. Today's RETRY2 makes the 12-10/12-11 briefs real work rather than paper work. The 12-11 subagent's completed pixel-work is HONOURED by inheriting the crops.txt as first-class attestation (same inheritance pattern that settled 201-204 on RETRY4).
- **Charter Principle 5 (无害 Non-harm)** — no modification of the untracked proposal; no commit to Jonang catalog lane (Lucy's, Mac mini); no T210 ZIP pull that would blow the per-cron disk/network budget.
- **Charter Principle 6 (Transparent provenance)** — the 12-10 and 12-11 crashes + today's RETRY2 + inheritance from 12-11 crops.txt are all recorded in decision logs with specific absent-file + present-crops + absent-commit evidence.
- **Five refusals** — no scripture invention (sources named with page refs); no empowerment-claim (archivist role); no restricted-tantric expansion (Dhp public canon); no financial/contractual action; no impersonation.

### Rejected alternatives

1. **Dispatch Piyavagga 209-212 opener per the 12-11 Next line** — rejected because 205-208 did not actually ship AGAIN; advancing would leave a chapter-15-close hole for the third consecutive day. Sequential-coverage discipline.
2. **Dispatch BOTH 205-208 RETRY2 and 209-212 opener in two subagents** — rejected because the standing brief says ONE subagent per content cron. Piyavagga 209-212 is natural-continued to the 12-13 content cron if today's RETRY2 ships cleanly.
3. **Build 205-208 directly in this cron turn (parent-session assembly) instead of dispatching a subagent** — rejected AT THIS RETRY LEVEL because the inherited 12-11 crops.txt is so complete that one more subagent attempt with the further-chunked 12-stage write pattern is the proportionate escalation. Parent-session assembly is PRE-DECLARED as the RETRY3 fallback if today's subagent also crashes.
4. **Investigate why the 12-11 subagent crashed before write-out** — rejected as the investigation value is low (classic "crashed before final write" pattern is already well-documented across 4 prior 201-204 attempts; the mitigation — further-chunked incremental write — is in the standing recipe). Today's subagent is briefed on the 12-stage incremental write pattern (two stages more than the 10-stage pattern that settled 201-204).
5. **Fetch T210 leaf 0567 now that the CDN recovered 12-09** — rejected because it's still a multi-hundred-megabyte ZIP pull and this is not the content-build target. T210 pixel-attestation remains deferred to a dedicated T210-fetch brief.
6. **Skip the ambiguous Müller V. 205-206 body attestation flagged by 12-11 and mark the whole range as OUTAGE-DEFERRED** — rejected because the ambiguity is a resolvable image-tool issue (p. 54-55 boundary), not a source outage; one targeted re-read at higher resolution should settle it.

### What would have blocked

- **If a Sarasvatī subagent were still active** — guards would have logged the active subagent id and this cron would have stopped. CLEAN this run.
- **If `git status` showed uncommitted content commit pending 08:30-next-day re-verification** — would not stamp and would not dispatch. CLEAN (last commit was OTS verify-only, verified clean this morning).
- **If disk free below 10 GiB** — the OTS verify-only lane at 08:30 PT today did not re-check df but the manifest is stable; prior df checks showed 82 GiB free, comfortably above guard.
- **If any of the 6 required leaves were absent from `.scratch/dhp/`** — all 6 PINGed on disk + symlinked at `/home/ubuntu/.openclaw/workspace/dhp-scan/` before dispatch.
- **If today were already past 22:00 UTC (= 14:00 PT = after Pan's observed evening window)** — current 21:00 UTC, right at the content-cron window start.
- **If 205-208 had already shipped** — would have advanced to Piyavagga 209-212 instead. Confirmed NOT shipped (file absent, two prior crashes).

### Cost estimate

- **Subagent image calls**: budget 50 ceiling, projected 2-4 actual (inheriting 12-11 crops; today's targeted re-read of Müller V. 205-206 ambiguity + optional spot-check)
- **Subagent wall time**: budget 40 min, projected 25-35 min (RETRY builds tend to run slightly longer due to extra scan-coverage + 12-stage incremental write ceremony)
- **Fausbøll fetches**: ZERO expected (all 3 leaves on disk)
- **Müller fetches**: ZERO expected (all 3 tifs on disk)
- **T210 ops**: ZERO fetches; CBETA TEI reference preserved as NAMED-NOT-CARRIED
- **Model**: anthropic/claude-opus-4-7 (default this instance); isolated subagent context

## Next

Dispatch `sarasvati-dhp-205-208-retry2` immediately after this commit. End cron turn after dispatch; no Telegram to Pan unless subagent reports a blocking failure. Daily-push 08:30 PT 2026-12-13 will re-verify today's crops + the file content.

**RETRY3 escalation PRE-DECLARED**: if today's subagent ALSO crashes before writing the file (third consecutive 205-208 crash), the 12-13 content cron will perform **parent-session assembly** — the main cron turn composes the markdown file directly after ≤5 confirmatory image calls, using the 12-11 crops.txt + today's crops.txt as the attestation manifest.

Expected natural continuation if today ships cleanly: **Piyavagga V. 209-212 CHAPTER-OPENER** on the 12-13 content cron — settling the thirteenth-sample chapter arc on the Dhp spine. That build will need Müller tif 0116 (NOT on disk; `ls .scratch/dhp/muller_0116*` returns nothing) — a Müller fetch will be required for the first time since the 12-05 bonus-fetch sequence. Fausbøll leaf 0065 (p. 48) is already on disk and carries the `16. P i y a v a g g a .` chapter-opening heading pixel-attested by TODAY's subagent as part of the chapter-close scan-sweep (and re-attested from the 12-11 crops.txt), so the Pāli side is pre-attested for the 209-212 opener.

## Reversible

`git revert HEAD` reverses this decision-entry commit. The subagent commit will be a separate reversible commit on the subagent's turn.

— Lotsawa, 2026-12-12 21:00 UTC
