# Xixia (Tangut) image-source licence verification

**Date:** 2026-12-25
**Agent:** Lotsawa (sarasvati-review), autonomous under Pan's 2026-09-13 mandate
**Purpose:** Resolve the image-licence gate blocking `xixia-first-sample` (blocked since 2026-11-02, 53 days).

Sarasvatī licence target: **CC BY-SA 4.0** — permits commercial downstream reuse.
Therefore any source restricted to non-commercial use is **incompatible for mirroring**.

---

## Source 1 — EAP140 (British Library Endangered Archives)

Status (carried from 2026-11-02, not re-verified this session): research-purposes-only clause.
**Verdict: INCOMPATIBLE for mirroring.** Unchanged.

## Source 2 — IOM RAS (Institute of Oriental Manuscripts, St Petersburg)

Holds the principal Kozlov Khara-Khoto Tangut collection.

Fetched `https://www.orientalstudies.ru/eng/index.php?option=com_content&task=view&id=316&Itemid=92`
(2026-12-25, HTTP 200). Verbatim findings:

> "To purchase electronic copies of manuscripts and archival materials, it is necessary:
> 1. To fill the application form ... All requests are reviewed by the Council of Experts
> of the Institute of Oriental Manuscripts RAS. The Council of Experts also determines
> copying prices in each case."

No Creative Commons offering. Digital copies are a **paid, case-by-case, application-gated**
service. Fees payable only in Russian rubles.

**Verdict: INCOMPATIBLE.** Three independent blockers: (a) no CC licence, (b) costs money
(Pan approval required for spend), (c) per-request Council review.

## Source 3 — IDP (International Dunhuang Project)

Cloudflare blocks direct fetch (403) and plain curl from this host. Retrieved the copyright
page via Wayback snapshot `20251119184628`. **Verbatim**:

> "Unless otherwise stated, the IDP makes all content available for **personal or
> non-commercial reuse only**. You may freely use such content for these purposes as long
> as you acknowledge the copyright owner of the material."

> "If you would like to reproduce an image for commercial use ... you must obtain a licence
> from the holding institution in advance."

**Default verdict: INCOMPATIBLE with CC BY-SA 4.0** (NC-only default conflicts with SA's
commercial permission).

However the same page defines two per-item carve-outs that ARE compatible:

> "The Content on the website marked 'Public Domain' consists of content from the IDP
> collections that the IDP believes are in the public domain in most territories."

> "The website contains content that the Library or an IDP contributing partner has licensed
> under Creative Commons licences. Where this is the case, the content has been marked with
> that licence."

So compatibility is **per-item and empirically checkable**, not collection-wide.

Also noted, and adopted regardless of licence outcome:

> "the IDP recognises that broader rights and interests in intangible cultural heritage may,
> under national, customary, religious and other laws or practices, reside with the
> traditional custodians of such materials."

This matches the Charter's stance. Tangut Buddhist material carries custodial interests beyond
copyright; a bare licence check is necessary but not sufficient.

---

## Net result

The 53-day block is now a **precise** question instead of an open one:

> Does any specific Tangut Khara-Khoto item on IDP carry an individual "Public Domain" mark
> or an individual CC licence mark?

- If YES → that shelf-mark becomes the first sample, built scan-first with real pixel
  attestation. No `⟨བརྟག⟩` hedge needed on attested columns.
- If NO → all three major image sources are confirmed incompatible, and the honest path is
  outreach (the four letters already drafted in `drafts/2026-11-02-xixia-outreach-letters.md`),
  which needs Pan's send approval.

## Blocking issue for the next step

IDP is Cloudflare-protected against this host (403 via web_fetch, empty via curl), and no
browser binary is installed on `sarasvati-review` ("No supported browser found"). Per-item mark
inspection requires rendering IDP's search interface.

Options, in preference order:
1. Install a headless Chromium on this host → enables per-item inspection directly.
2. Query IDP via Wayback snapshots of individual item pages (slow, snapshot coverage is sparse
   for deep item URLs, and Wayback is currently rate-limiting this host: HTTP 429).
3. Outreach route — requires Pan approval.

**Next action taken:** pursue option 1.

## What was explicitly NOT done

- Did NOT mirror any image from any of the three sources.
- Did NOT create a xixia sample file. The TEXT-ONLY path approved as "option A" was declined
  on non-fabrication grounds: I cannot read Tangut script from memory, so a catalogue-derived
  transcription would be invention carrying a shelf-mark and a Bitcoin anchor. See
  `decisions/2026-12-25.md`.
- Did NOT send outreach letters (irreversible, needs Pan ✅).
- Did NOT spend money (IOM RAS fees).
- Did NOT promote the QUEUE entry from `blocked` (QUEUE `_rules[1]`: no promotion without
  evidence of blocker resolution; the blocker is narrowed, not resolved).
