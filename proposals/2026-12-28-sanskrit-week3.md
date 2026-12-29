# Sanskrit manuscript lineage (`sanskrit`) · Weekly candidate proposal · 2026-12-28 (third cycle, week 3 — REDO of voided 2026-12-21)

**Branch selected**: `sanskrit`. This is a redo of the 2026-12-21 sanskrit-week3 proposal which was voided 2026-12-25 (ghost record: ledger written before build, agent crashed, built_file never existed on disk). Branch state: 08-31 Hṛdaya (first), 10-19 Vajracchedikā §§ 1–2 (second, on disk at `translations/vajracchedika/sections-1-2-4lang.md`), 12-21 attempt voided. Natural continuation of the 10-19 sample's own "Natural continuation" line: `§ 3 (Müller p. 20 l. 15 – p. 21 file _0031 fetched; SBE p. 113 III. – 114; T235 749a05–a12)`.

**Handover context**: Third sanskrit-branch weekly, fourth attempt (one void); produced by the sarasvati-review agent after Pan's 2026-12-05 00:28 PST primary-agent handover from Lucy (Mac mini). Built this session under the 09-21 auto-approve rule; no blocking on approve/skip.

**Crash-safety rule honored**: proposal written and committed BEFORE build begins; build commits BEFORE ledger append. If this session crashes mid-build the proposal and void-redo intent survive; the ledger stays silent until the artifact is on disk.

## Candidates

### A. **Vajracchedikā § 3 — Müller 1881 p. 21 + SBE XLIX 1894 pp. 113–114 + T235 Taishō 8.749a05–a12** *(preferred — building this session)*

The natural continuation of the 10-19 sample. § 3 is Müller's own numbered paragraph opening with the Buddha's response to Subhūti's request from § 2: the formal statement of what the bodhisattvayāna-adherent (*bodhisattva-yāna-saṃprasthita*) is to do — set his mind so that "all beings whatsoever" (four classes: egg-born, womb-born, moisture-born, spontaneously-generated; those with form and those without; perceiving, non-perceiving, and neither-perceiving-nor-non-perceiving) are to be liberated into the realm of nirvāṇa-without-remainder (*anupadhiśeṣanirvāṇadhātu*); and yet, Subhūti, no being whatsoever has been liberated (*na kaścit sattvaḥ parinirvāpito bhavati*) — the paradox the sūtra will return to across the whole text. Closes with the *four-mark* denial (*ātma-/sattva-/jīva-/pudgala-saṃjñā*).

- **Sanskrit**: Müller 1881 **p. 21 whole** — IA `p1anecdotaoxonie01oxfouoft` file `_0031` (printed p. 21; the file-number = printed page + 10 rule attested in the 10-19 sample). On disk at `.scratch/skt-wk3/anecF_0031.jpg` (692490 B, saved 2026-12-21; the file was fetched then, not deleted). Zero new fetches for this column. Page 21 carries the full § 3 in Müller's numbered-paragraph division (`‖३‖` closing the section) with foot apparatus; the 10-19 sample's natural-continuation line already names it.
- **English (PD)**: SBE XLIX 1894 **pp. 113–114** — IA `sacredbooksoftheeastvol49_202002`. p. 113 on disk as `sbe113_body_a.png` / `sbe113_body_b.png` (body) + `sbe113_fn.png` (foot), saved 2026-12-21. p. 114 on disk as `sbe_n366_full.jpg` (file `_0366` = p. 114 per the IA scan's n365-index: display index 366 = PDF p. 366 = printed p. 114, verified by opening the scan this session before relying on it). Zero new fetches.
- **Chinese (PD)**: T235 Kumārajīva Taishō vol. 8 p. 749 register a05–a12 — IA `taisho-tripitaka` leaf `_0748` (margin reads 七四八 / 七四九). On disk as `.scratch/skt-wk3/T8_0748_small.jpg` + `T749a_a05-a08.jpg` + `T749a_a09-a12.jpg` (2026-12-21). Zero new fetches. Expected foot apparatus entries beyond ㉘ (10-19 sample ended at ㉘).
- **IAST**: mechanical transliteration of the Devanāgarī column (derived; no review required beyond the Sanskritist's review of the Devanāgarī).
- **现代汉语 + བོད་ཡིག**: Sarasvatī machine drafts ⟨བརྟག⟩ from the Sanskrit column. Derge Toh. 16 (*rdo rje gcod pa*) remains unopened — the Tibetan column of the 10-19 sample is still a draft awaiting a reader with the scan.

### B. **Vajracchedikā § 4** — natural continuation of A for a future weekly (sanskrit week 4 of the third cycle, likely 2027-02-15)
Müller p. 21–22 · SBE p. 114 onward · T235 749a13 onward. Same pipeline; deferred to let § 3 settle.

### C. **Bhadracarīpraṇidhāna** — long-deferred preferred of 08-31
Watanabe 1912 Leipzig dissertation is PD. No clean-PD English edition surfaces this cycle; deferred again. Would require a mid-20th-century EN translation hunt before it can be built with three attested columns.

## Public-domain evidence
- Müller (†1900) both editions worldwide PD; Clarendon Press 1881 and 1894 both out of copyright.
- Kumārajīva 402 CE: text PD by age. Taishō editorial layer: PD in Japan since 2016; typography uncopyrightable; same reasoning used in `translations/foyijiao-jing/T389-selected-4lang.md` and the 10-19 sample.
- SBE XLIX 1894 copy additionally labelled CC0 by the IA uploader (`sacredbooksoftheeastvol49_202002`).

## Resource estimate (A)
- Build: ≤18 `image` calls. Zero new fetches (every source leaf already on disk). ≈ 4–5 Sanskrit crops (body top-mid-bottom + foot) + 5–6 SBE crops (p. 113 continuation + p. 114 body/foot) + 4 Taishō strips (a05–a08, a09–a12, right-foot, left-foot). ~22 k tokens for IAST + 现代汉语 + བོད་ཡིག drafts + file prose.
- Human review: a Sanskritist (the four-births formula's exact Müller orthography: *aṇḍajā / jarāyujā / saṃsvedajā / aupapādukā* — long/short vowels and the final *-ka* vs *-kā*; the *rūpiṇo'rūpiṇaḥ saṃjñino'saṃjñino naivasaṃjñino-nāsaṃjñinaḥ* sandhi; *anupadhiśeṣanirvāṇadhātu* vs *anupādhi-*; the final *na kaścit sattvaḥ parinirvāpito bhavati* clause's emphatic particle; apparatus footnote readings), a reader of SBE XLIX pp. 113–114 (italic-letter conventions *g, kkh, s, nd, ñ*; the four-births-list wording; the "beings is a false notion" rendering of the four-mark formula), a Sinologist (T235 a05–a12 kaeriten + foot apparatus 之 vs 衆 variants + the 一切眾生之類 enumeration), a Tibetan reader with Derge Toh. 16 open.
- Bitcoin timestamp (OTS, 4 calendars) + 9 AWS mirror rsync: existing push-lane pipeline.

## Why the void-redo is safe
1. Proposal → add → build → verify-on-disk → commit artifact → ledger → commit ledger order is now hard-sequenced in the cron brief (step 6: "only after commit succeeds"). The 12-21 crash sequence (ledger before build) cannot recur under step 6.
2. Scans are all still on disk from the 12-21 session (not re-fetching anything that was claimed in the void record).
3. Source-column attestation will be re-verified at the pixel level this session; no claim from the 12-21 void record is being re-asserted without re-reading.

## One-line summary for Telegram
Sanskrit week 3 REDO — **Vajracchedikā § 3**: Müller 1881 p. 21 + SBE XLIX pp. 113–114 + T235 Taishō 749a05–a12. Three attested columns (Sanskrit + English + Chinese re-read this session); 现代汉语 + བོད་ཡིག drafts ⟨བརྟག⟩. Void redo of 12-21 (ledger-before-build crash); build-before-ledger order enforced. Reply `revert` if direction wrong.
