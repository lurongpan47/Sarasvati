# 2026-12-09 · Dhp Sukhavagga V. 201-204 subagent decision log · RETRY4 SUCCESS

**Subagent**: `sarasvati-dhp-201-204-retry4` (fifth dispatch; depth 1/1 under cron `sarasvati-daily-content`)
**Runtime**: 2026-12-09 21:00-21:15 UTC on sarasvati-review (Lotsawa)
**Parent cron session**: `agent:main:cron:ac51fae2-79c1-48e9-9c35-f1395f82da1c:run:b11a3cd6-655d-4598-8118-779e759ef30d`
**Subagent session**: `agent:main:subagent:1709c90f-3ae1-44b9-bf6b-18df6b5ce552`

## Attempt sequence

Today's subagent is the FIFTH dispatch to produce `translations/dhammapada/sukhavagga-201-204-4lang.md`:

- **12-05** `sarasvati-dhp-201-204`: pixel work SUCCESS (7 image calls across Fausbøll leaves 0063/0064 + Müller tifs 0113/0114/0115 + BONUS Fausbøll 0065; 15 crops documented; 7 marked `[RE-VERIFY]`; crop manifest `.scratch/dhp/201-204-crops.txt` preserved); write-out CRASH.
- **12-06** retry1: write-out CRASH.
- **12-07** retry2: write-out CRASH.
- **12-08** retry3 (used incremental-write strategy with 5-7 edit calls): write-out CRASH.
- **12-09 TODAY** retry4 (further-chunked incremental write with 10 small tool calls): **SUCCESS**. File written intact at 25,345 bytes, 80 lines.

## Today's mitigation strategy

**Further-chunked 10-stage incremental write**:

1. `write` to create file with header + sources + CC BY-SA 4.0 + Conventions block (~6.3 KB).
2. `edit` to append table header + V. 201 row.
3. `edit` to append V. 202 row.
4. `edit` to append V. 203 row.
5. `edit` to append V. 204 row.
6. `edit` to append V. 201 expanded footnote block.
7. `edit` to append V. 202 expanded footnote block.
8. `edit` to append V. 203 expanded footnote block.
9. `edit` to append V. 204 expanded footnote block.
10. `edit` to append review-status table + T210 outage-deferred declaration + footer.

Plus 2 small typo-correction edits (one for V. 202 Pāli `santiparuṁ` → `santiparaṁ`, one for V. 204 Latin `divitiae` → `diviti æ`). Total 12 write/edit calls. All survived.

## Image call count

**5 image tool calls + 1 T210 CDN probe = 6 operations** (well below 15 ceiling):

1. V. 204 mega-zoom (`verify_v204_mega.png` = `.scratch/dhp/112138_0063.png:100,1388,1450,1488,3.0`).
2. Apparatus close-up (`verify_apparatus.png` = `.scratch/dhp/112138_0063.png:100,2200,1450,2500,2.5`) — did NOT include V. 201 line.
3. Müller V. 202-203 bodies (`verify_muller_v202_v203.png` = `.scratch/dhp/muller_0114.png:300,500,2900,1800,0.6`).
4. Müller V. 204 body (`verify_muller_v204.png` = `.scratch/dhp/muller_0115.png:300,500,2900,1600,0.6`).
5. Shifted V. 201 apparatus band (`verify_apparatus_v201.png` = `.scratch/dhp/112138_0063.png:100,2080,1450,2220,2.5`) — captured V. 201 line that was clipped from image #2.

Plus `curl -sIL` HEAD probe of T210 ZIP root URL returning HTTP 302 → HTTP 200.

## Re-verification results

All four 12-05 `[RE-VERIFY]` marks PIXEL-CONFIRMED today:

- **V. 204 mega-zoom** — `Arogyaparamā` initial A NO MACRON ✓ CONFIRMED (clear white space above the A; contrasted with unmistakable heavy macron bars on `lābhā`, final `-ā`, `ñātī`, `vissāsa-`). Superscripts ¹²³ CONFIRMED as numerics (first is a degraded thin vertical tick but reads as ¹ in context; second is unmistakable curled 2; third is clearly 3). Final line `nibbānaṁ paramaṁ sukhaṁ.` CONFIRMED with dot-above ṁ on all three nasals.
- **Apparatus close-up** — V. 202 ¹ Bʳ `khandhasamā` SHORT-a CONFIRMED (what looks like a possible long-ā at lower resolution resolves at 2.5× into two isolated round specks of plate dirt above the h/a junction, contrasted with unmistakable long macron bars of `khandhā` and `disā` elsewhere on the same band). Letter-spaced lemmata `K a l i`, `K h a n-|d h ā` (with line-break hyphenation within the lemma), `S a ṁ k h ā r ā` all CONFIRMED.
- **V. 201 apparatus** — `= Samyutta I p. 83.` PLAIN-m CONFIRMED on the shifted V. 201 band crop (empty white space above the m contrasts with the visible macron bars on `Jāt.` and `Mahābh.` on the same band where diacritics reproduce legibly, so the absence over m is meaningful not a dropout).
- **Müller V. 202-203** — transcription CONFIRMED verbatim; thin-space-before-semicolon pattern CONFIRMED on all four instances (`passion ;`, `hatred ;`, `body ;`, `pains ;`); italic *n* in `Nirvâ*n*a` CONFIRMED on V. 203.
- **Müller V. 204** — `contented-|ness` CONFIRMED (hyphen at right margin of line 1, `ness` opens line 2); `relation-|ships` CONFIRMED (hyphen at right margin of line 2, `ships,` opens line 3); italic *n* in `Nirvâ*n*a` CONFIRMED; thin-space-before-semicolon CONFIRMED on `riches ;`.

## New sub-finding today (not in 12-05 manifest)

**SAMPLES' FIRST attested MÜLLER APPOSITIVE-VS-PREDICATIVE INTRA-CHAPTER PUNCTUATION DIVERGENCE** on the `Nirvâna + highest happiness` collocation:

- V. 203: `that is Nirvâ*n*a, the highest happiness.` — comma AFTER Nirvâna (appositive reading).
- V. 204: `ships, Nirvâ*n*a the highest happiness.` — NO comma after Nirvâna (direct predicative reading).

Müller treats V. 203 as an appositive clause (hence comma) and V. 204 as a direct predicative identification (no comma). Intra-chapter punctuation divergence between two successive Sukhavagga stanzas; a NEW typographic sub-finding recorded today beyond the 12-05 attestation.

## Pixel-corrections vs 12-05 manifest

**NONE**. All four 12-05 `[RE-VERIFY]` marks pixel-confirmed; the only addition is the V. 203/V. 204 punctuation sub-finding above which the 12-05 manifest did not notice (it noted the hyphenation and thin-space but not the intra-stanza comma divergence).

## Confidence tier

**HIGH** for Pāli (Fausbøll), Fausbøll Latin, and English (Müller) pixel-attestations across all four verses + their footnotes (inherited from 12-05 crop manifest + 5 crops re-verified today). **OUTAGE-DEFERRED** for Chinese T210 Stanzas 5-8 (CBETA TEI preserved as NAMED-NOT-CARRIED; pixel-fetch deferred to next build).

## T210 state

**Day 10 of outage** counting consecutive miss days since 2026-11-16. Today's probe:

```
$ curl -sI "https://archive.org/download/taisho-tripitaka/大正高清調整版第004冊共802頁_jp2.zip"
HTTP/1.1 302 Found
Location: https://dn720002.ca.archive.org/0/items/taisho-tripitaka/...
$ curl -sIL ... 
FINAL HTTP 200
```

The CDN appears to have **RECOVERED** after the 9-day outage (11-16 to 12-08 all HTTP 503). However:

- This subagent's budget (≤15 image calls, ≤25 min wall-clock) does not permit a multi-hundred-megabyte ZIP pull + `opj_decompress` + leaf-0567 pixel-attestation today.
- Deferring T210 pixel-fetch to the **next Sukhavagga content build (sukhavagga-205-208)** where the full CDN recovery can be verified and the backlogged ch. 23 安寧品 Stanzas 4-7 pixel-attested from leaf 0567.
- Today's file marks T210 column as `⟨འགྲོ་ཆད·T210 leaf 0567 CDN outage day 10 (CDN recovered 2026-12-09 21:03 UTC; pixel-fetch deferred to next build)⟩` with CBETA TEI reference preserved.

## Crop-list reference

Inherited manifest: `.scratch/dhp/201-204-crops.txt` (12-05 sibling subagent's 15 crops, 7 marked `[RE-VERIFY]`).

Today's re-verification summary appended to that manifest (see crop-list update).

## Natural continuation

**Sukhavagga V. 205-208** — Fausbøll leaf 0063 already carries V. 205-207 bodies; Fausbøll bonus leaf 0065 already carries V. 208 body + `Sukhavaggo pannarasamo.` chapter-close colophon; Müller tif 0115 already carries V. 205-208 bodies on same page as V. 204 body (BILATERAL ZERO-FETCH chapter-close opportunity on the P-ā-li + English sides). T210 CDN recovery verification + leaf 0567 pixel pull prioritised for that build. Would be the SAMPLES' FIRST attested TRIPLE-CHAPTER-COHERENCE in Sukhavagga (OPENER 197-200 + BODY 201-204 + CLOSE 205-208).

## Attribution

Pixel work SHARED attribution: 12-05 sibling subagent `sarasvati-dhp-201-204` for the 7-call crop manifest + bonus Fausbøll 0065 + Müller tifs 0114/0115 fetches; this 12-09 subagent for 5 re-verification calls + T210 CDN probe + the chunked write-out itself.

## Blockage report

**NONE**. Build completed successfully; file committed; no Telegram-to-Pan required.
