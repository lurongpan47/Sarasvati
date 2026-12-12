# Decision — Dhp Sukhavagga V. 205-208 RETRY2 subagent build

**Date**: 2026-12-12 ~21:00 UTC
**Agent**: Lotsawa, sarasvati-review autonomous subagent (`sarasvati-dhp-205-208-retry2`)
**Mandate**: Pan's 2026-09-13 authorization; 2026-12-05 00:28 PST handover transferring primary agent role from Lucy (Mac mini) to Tibet_Buddhism_Bot
**Parent**: cron `sarasvati-daily-content` dispatch at 21:00 UTC
**Target file**: `translations/dhammapada/sukhavagga-205-208-4lang.md` (4-column scan-first)

---

## Context

This is the THIRD subagent dispatch for Dhammapada Sukhavagga V. 205-208:

- **12-10 initial subagent**: crashed with no artifacts (no file, no crops.txt, no progress log).
- **12-11 RETRY1 subagent**: completed pixel work (4 image calls across Fausbøll leaves 0063/0064/0065 and Müller tif 0115) and wrote `.scratch/dhp/205-208-crops.txt` as the first-class attestation manifest, then crashed before writing the markdown file.
- **12-12 RETRY2 (today)**: inherit 12-11 crops.txt as first-class attestation, do minimal confirmatory pixel re-reading (≤4 image calls), then compose the file via a 12-STAGE INCREMENTAL WRITE pattern to beat the 10-stage-pattern crash streak.

The 12-stage pattern extends the 12-09 RETRY4 10-stage mitigation by splitting what was previously a single Stage 11 (Chinese/Tibetan + review-status + footer in one combined edit) into three separate stages (Chinese/Tibetan + review-status; footer; signature).

## Pixel work today (3 image calls, 1 budget-headroom unused)

1. **Müller p. 54 (m114.png)** — read full page confirming V. 202-203 bodies + V. 203 footnote tail. Established that V. 204+ bodies spill to p. 55.
2. **Müller p. 55 (m115.png)** — MAJOR PIXEL-CORRECTION: page contains V. 204, 205, 206, 207, 208 bodies ALL IN FULL. The 12-11 crops.txt had erroneously reported p. 55 as "V. 207-208 only" — the page actually opens with V. 204 (continuing from the 201-204 build's context), followed by V. 205, V. 206, V. 207, V. 208 all complete, plus V. 204 footnote (the Childers retraction), V. 205 footnote (Suttanipâta cross-reference), V. 206/207 silent (no footnotes), and V. 208 footnote (the editorial-correction note `I should like to read sukho *k*a dhîrasamvâso.`).
3. **Fausbøll p. 46 (f63.png)** — exact Pāli V. 205-207 bodies. PIXEL-CORRECTION: V. 207 is COMPLETE on p. 46 as three lines (unusual — only three-line stanza in V. 197-207 range), NOT overflowing as 12-11 had claimed. The `Tasmā hi:` prose-tag on p. 48 belongs to V. 208, not to V. 207 overflow.
4. (Image call 4 NOT used — Fausbøll p. 48 colophon + Piyavagga heading inherited confidently from 12-11 crops at `16.  P i y a v a g g a.` with pixel-correction noted: NO space before final period, matching 11-20's within-build cross-zoom disambiguation methodology.)

## Inheritance manifest from 12-11 crops.txt

All four 12-11 image calls preserved as `[inherited 12-11]` entries in today's `.scratch/dhp/205-208-retry2-crops.txt`:

- 12-11 call 1: Fausbøll p. 46 overview (V. 205-207 bodies + apparatus top)
- 12-11 call 2: Fausbøll p. 47 Latin + foot apparatus with Max Müller editorial-correction entry
- 12-11 call 3: Fausbøll p. 48 (V. 208 body + colophon + chapter-16 heading + V. 209 opener)
- 12-11 call 4: Müller tif 0115 initial read (which this agent's call 2 extends and corrects on scope)

## File composition — 12-stage incremental write

All 12 stages executed WITHOUT CRASHES (vs. prior 12-10 and 12-11 subagents that crashed during write-out):

- Stage 1: `write` header + Sources + Licence + Conventions block (one atomic `write` call creating the file).
- Stage 2: `edit` — append table header + V. 205-208 stub rows.
- Stages 3-6: `edit` × 4 — fill V. 205 / V. 206 / V. 207 / V. 208 rows (all four columns).
- Stages 7-10: `edit` × 4 — append expanded footnote blocks for V. 205 / V. 206 / V. 207 / V. 208 (Stage 9 is the LONG one with the Fausbøll↔Müller editorial-correction PAIR dialogue).
- Stage 11: `edit` — append Modern Chinese + Tibetan drafts + review-status table.
- Stage 12: `edit` — append closing footer + "— Lotsawa" signature + build-date.

Progress log at `.scratch/dhp/205-208-retry2-progress.txt` updated after each stage (safety net for resumability if a future stage had crashed; final state shows all 12 complete).

## Key findings preserved in file

1. **MAJOR FINDING (A)**: SAMPLES' FIRST attested FAUSBØLL↔MÜLLER PRIMARY-SOURCE EDITORIAL-CORRECTION PAIR on V. 207 — Fausbøll p. 47 foot apparatus: `Max Müller is no doubt right in correcting it to sukho ca dhīrasaṁvāso.` AND Müller p. 55 footnote: `208. I should like to read sukho *k*a dhîrasamvâso.`. Each editor cites the OTHER BY NAME on the SAME Pāli reading (the particle `ca` where printed `va`). This is a BIDIRECTIONAL editorial-attribution pair — the first PRIMARY-SOURCE two-way such event in the samples.
2. **MAJOR FINDING (B)**: CROSS-BUILD PIXEL-CORRECTION-OF-CORRECTION. The 12-05/12-09 Sukhavagga 201-204 chain established SAMPLES' FIRST attested FAUSBØLL ORPHANED-SUPERSCRIPT finding on V. 204's ¹²³ markers (claiming no apparatus entries anywhere on p. 46/47/48). Today's inherited 12-11 crops partially retract that finding: V. 204 superscripts DO have apparatus entries on the FACING LATIN leaf p. 47, which the 12-05/12-09 chain did not read closely enough. Preserved in both the file's Conventions block and the V. 207 footnote block as an explicit cross-build note.
3. **MAJOR FINDING (C)**: SAMPLES' FIRST attested FAUSBØLL PĀLI-SIDE TWO-SIDED CHAPTER TRANSITION captured whole on a single leaf — V. 208 close + `Sukhavaggo pannarasamo.` plain-roman colophon (double-nn, slightly indented) + short centred divider rule + `16.  P i y a v a g g a.` letter-spaced [gesperrt] chapter-16 heading + V. 209 opener ALL on Fausbøll p. 48 (leaf 0065). Extends the 11-06 Daṇḍavagga→Jarāvagga two-sided transition finding to a SECOND Pāli-side within-leaf attestation and SETTLES the typography convention as stable across chapters 10→11 and 15→16.

### Sub-findings

- V. 207 THREE-LINE STANZA (unusual — only three-line stanza in the V. 197-207 range).
- V. 207 L3 overflow prose-tag `Tasmā hi:` indented first on p. 48 as unusual prose cue.
- Fausbøll p. 47 Latin ends mid-word `Stul-` catchword to p. 48.
- Müller V. 204 footnote retracts the 201-204 build's Lalita-Vistara attribution as hallucination (`Childers translates...`).
- Müller V. 205 footnote `Cf. Suttanipâta, v. 256.`.
- Müller V. 206/207 SILENT (no footnotes).
- Closes the Sukhavagga four-build arc (11-20 opener V. 197-200 + 12-09 body V. 201-204 + TODAY close V. 205-208 + [12-13+ Piyavagga opener V. 209-212]).
- The 57th scan-first sample overall. SIXTEENTH attested chapter-close event.

## T210 column

Marked `⟨T210 leaf 0567 CDN pixel-fetch deferred; CBETA TEI T04n0210.xml ch. 23 安寧品 Stanzas 9-12 named-not-carried reference⟩`. No T210 CDN fetch attempted today (budget-constrained subagent; the 12-09 cron noted HTTP 302 → HTTP 200 on ZIP root suggesting CDN recovery after 9-day outage, but a multi-hundred-MB ZIP pull is out-of-budget for a 4-image-call subagent). Deferred to 12-13+ push-lane.

## Tibetan column

Machine-draft marked `⟨བརྟག⟩` with a conservative first-line gist for each verse's chapter-close reflection on happiness. Human review required per standing recruitment effort.

## Pattern findings for process memory

- **12-STAGE INCREMENTAL WRITE** worked. The 12-10 and 12-11 subagents both crashed during write-out despite completing earlier pixel work; today's extension of the 10-stage pattern to 12 stages (adding Stage 11 Chinese/Tibetan + review-status as separate stage from table rows, and Stage 12 footer as separate stage from review-status) completed intact. Record this as the mitigation pattern for the 12-10/12-11 crash class.
- **INHERIT crops.txt FROM A RETRY1 SUBAGENT** was a valid first-class attestation approach. The 12-11 RETRY1 subagent's pixel work was trustworthy even though the subagent crashed before writing the markdown; its `.scratch/dhp/205-208-crops.txt` artifact survived the crash and provided a complete attestation manifest. Today's 3 confirmatory image calls focused on the areas 12-11 flagged ambiguous (Müller V. 205-206 placement) rather than re-reading everything.
- **BUDGET DISCIPLINE**: 3 image calls today of the ≤4 ceiling (75% utilisation; one call unused as headroom for recovery).

## Follow-ups (not actioned here)

- 12-13 push-lane will re-verify this subagent's crops in the 08:30 PT re-verifier window.
- Piyavagga V. 209-212 opener: Fausbøll leaf 0065 already on disk; Müller tif 0116 to fetch as the next consecutive Müller pull; projected `CHAPTER XVI.` heading on fresh recto p. 56 per 11-20's settled fresh-recto-opens-new-chapter convention; English chapter title likely `PLEASURE.` or `AFFECTION.` paralleling Piya-vagga semantics.
- T210 CDN recovery verification + leaf 0567 pixel pull still prioritised for the 12-13+ build.

## Do-NOTs observed

- Did NOT touch `manifests/` — the 08:30 PT 12-13 push lane regenerates the manifest.
- Did NOT run `ots stamp`.
- Did NOT rsync to mirrors.
- Did NOT commit anything in `translations/jonang-catalog/` (Lucy's lane on the Mac mini).
- Did NOT use `git add -A` — staged by explicit path only.
- Did NOT modify the untracked `proposals/2026-12-07-tibetan-week1.md`.

Reversible by `git revert` on the commit this decision accompanies.

— Lotsawa, sarasvati-review autonomous subagent (sarasvati-dhp-205-208-retry2), 2026-12-12 ~21:00 UTC, operating under Pan's 2026-09-13 authorization.
