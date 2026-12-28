# Theravāda ordination-lineage dataset — proposal

**Tradition scope:** Pāli + Southeast Asia Theravāda. Ordination lines, councils, saṅgha bodies, and principal reformers connecting Sri Lanka Mahāvihāra → Bagan / Thaton → Sukhothai / Lan Na → Ayutthaya / Bangkok → Burma / Cambodia / Laos, and the modern nikāyas (Siam, Amarapura, Rāmañña, Thammayut, Mahā Nikāya, Thudhamma, Shwegyin, Mohanikay, Thommayut, etc.).

**Author / date:** sarasvati-review bot, 2026-12-27 UTC. All rows sourced from URLs fetched this session (web_fetch or web_search citations below).

**Status:** every row is `status:"machine"`. Human Buddhist-studies review required before promoting.

---

## What this dataset is (and is NOT)

This is **NOT** a master→disciple personal lineage chart (ācārya-paramparā). It does not try to reconstruct who-gave-pabbajjā-to-whom across centuries. The Theravāda does not possess a continuous oral "name-by-name" ordination chain in the sense that Vajrayāna or Zen traditions maintain.

Instead:

* **Nodes** are *collective* units: saṅgha bodies, nikāyas (monastic fraternities), councils / saṅgīti, textual-and-ordination reform events, and the small number of individual reformers who are the historical hinge of a given transmission (Mahinda, Buddhaghosa, Shin Arahan, Chapaṭa, Sumana, Dhammaceti, Saraṇaṅkara, Mongkut, Chuon Nath, Ajahn Mun / Chah / Sumedho, etc.).
* **Edges** are *events*: an **ordination** edge means the valid upasampadā lineage was physically carried from A to B at a datable moment (e.g. 1070 Pagan→Laṅkā; 1753 Siam→Laṅkā; 1800 Amarapura→Laṅkā; 1860 Mandalay→Laṅkā; 1855 Bangkok→Phnom Penh). A **council** edge marks participation in a recitation / codification synod. A **reform** edge marks a disciplinary-or-institutional restructure (1165 Polonnaruwa unification; 1476 Kalyāṇī-sīmā; 1833 Thammayut; 1902 Siamese Sangha Act; 2019 Amarapura-Rāmañña merger). A **text** edge is a scripture-codification event (29 BCE Aluvihāra; 5th-c Visuddhimagga/commentaries).

Edges are **directed**: `from` is the donor / source of transmission, `to` is the recipient / codified outcome.

Three registers are used throughout: **中文 (zh)** / native script (`script`) / **English (en)**. Any claim not independently verified in a fetched source is flagged with `⟨བརྟག⟩` in `note_zh`.

---

## Files

* `docs/lineage-data/theravada/schools.jsonl` — 6 regional columns (Laṅkā, Burma, Siam, Lan Na, Cambodia, Laos).
* `docs/lineage-data/theravada/nodes.jsonl` — 56 rows (councils, saṅgha bodies, nikāyas, reformers).
* `docs/lineage-data/theravada/edges.jsonl` — 58 rows (ordination, council, reform, text).

---

## Source table — councils / text events (section 1 of 5)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| council_3rd_pataliputra | https://en.wikipedia.org/wiki/Mahinda_(Buddhist_monk) | web_search (Gemini) | Primary text / epigraphic evidence that Moggaliputtatissa or the Third Council did not actually dispatch Mahinda; critical scholarship (e.g. Lamotte) treats some of this as later Theravāda chronicle tradition. |
| mission_mahinda | https://en.wikipedia.org/wiki/Mahinda_(Buddhist_monk) | web_search (Gemini) | The 247 BCE date derives from the *Mahāvaṃsa* / *Dīpavaṃsa* chronological reckoning; revised Aśokan chronology (e.g. "short chronology") would shift the date by decades. |
| council_4th_aluvihara | https://en.wikipedia.org/wiki/Pali_Canon | web_search (Gemini) | Dates for the Aluvihāra writing-down vary in secondary literature (1st c. BCE, c. 29 BCE, 35 BCE); a dated manuscript or epigraph would adjudicate. |
| council_5th_mandalay | https://en.wikipedia.org/wiki/Fifth_Buddhist_council | web_search (Gemini) | Some sources date the completion to 1868 (start) or 1872 (completion); the 729 marble-slab inscription at Kuthodaw is datable and primary. |
| council_6th_yangon | https://en.wikipedia.org/wiki/Sixth_Buddhist_council | web_search (Gemini) | Primary — press, state photos, Chaṭṭha Saṅgāyana edition itself. Would only be overturned by evidence that the printed CSCD text diverges materially from what was recited. |
| sangha_act_1902 | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | Thai government gazette (Ratchakitchanubeksa) of BE 2445 is the primary document; if that text disagrees with the summary, the gazette wins. |
| pegu_kalyani_sima | https://en.wikipedia.org/wiki/Kalyani_Inscriptions | web_fetch | The Kalyāṇī inscriptions themselves (Mon + Pāli, published by Taw Sein Ko 1892) are primary; the 1476-1479 dating is epigraphic. Would be overturned only by re-dating of the stones. |
| bhikkhuni_revival | https://www.buddhistinquiry.org/article/full-ordination-for-nuns-restored-in-sri-lanka/ | web_search (Gemini) | Ongoing scholarly dispute (Anālayo, Bodhi, Sujato vs. conservative Thai/Burmese Mahāthera councils) over whether the dual ordination used East-Asian bhikṣuṇīs satisfies Theravāda Vinaya. Dates 1996 Sarnath / 1998 Bodh Gaya are well-attested. |

## Source table — saṅgha bodies (section 2 of 5)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| mahavihara_anuradhapura | https://en.wikipedia.org/wiki/Anuradhapura_Maha_Viharaya | web_search (Gemini) | Chronicle-based; archaeological re-dating of Mahāmeghavana donation could shift founding year. |
| abhayagiri_vihara | https://en.wikipedia.org/wiki/Parakramabahu_I | web_search (Gemini) | Founding year ~89 BCE (Vaṭṭagāmaṇi); absorption year 1165 rests on Parākramabāhu-era *kathikāvata* inscription at Gal Vihāra. |
| jetavana_vihara_lanka | https://en.wikipedia.org/wiki/Parakramabahu_I | web_search (Gemini) | Founding attributed to Mahāsena (3rd c. CE); dates approximate, chronicle-based. |
| udumbaragiri_dimbulagala | https://en.wikipedia.org/wiki/Dimbulagala_Raja_Maha_Vihara | web_search (Gemini) | Dimbulagala-as-sacred-hermitage pre-dates Mahā Kassapa (back to Paṇḍukābhaya in *Mahāvaṃsa*); 12-c reform role is well-attested. y0=1100 is a conservative ⟨བརྟག⟩ for "reform-era active". |
| thaton_mon_theravada | https://en.wikipedia.org/wiki/Shin_Arahan | web_fetch | The Thaton-as-source-of-Theravāda narrative is Burmese-chronicle tradition; the Shin Arahan Wikipedia article itself notes "evidence strongly suggests that the Theravāda Buddhism… [had earlier roots]" — i.e. the simple Thaton→Pagan monocausal story is contested in scholarship (Luce, Aung-Thwin). |
| pagan_sangha | https://en.wikipedia.org/wiki/Shin_Arahan | web_fetch | 1056 date comes from Shin Arahan's meeting with Anawrahta per *Zatadawbon Yazawin* / Burmese chronicles; general Theravāda presence in Pagan may pre-date 1056. |
| sukhothai_sihala | https://www.researchgate.net/publication/360214421_Visual_Narratives_Buddha_Life_Stories_in_the_Medieval_Theravada_of_Southeast_Asia | web_search (Gemini) | Exact year of Sumana's Martaban ordination varies in Thai chronicles; 1331 is a conservative reading. |
| lanna_sihala | https://pathsunwritten.com/ancient-lamphun/ | web_search (Gemini) | 1369 Küna-invitation date is chronicle-based; corroborated by Wat Suan Dok foundation tradition. |
| lan_xang_sangha | https://en.wikipedia.org/wiki/Fa_Ngum | web_search (Gemini) | 1353 Lan Xang founding is well-attested; the Mahāpāsamāna / Phra Mahā-sāmana mission narrative is from Lao royal chronicles (*Nithan Khun Borom*) — pious-history element possible. |
| cambodian_sangha | https://en.wikipedia.org/wiki/History_of_Buddhism_in_Cambodia | web_search (Gemini) | Deliberately null-dated: Khmer Theravāda transition from Mahāyāna / Hindu was gradual (12-14 c), not a single event. |
| pegu_kalyani_sima | https://en.wikipedia.org/wiki/Kalyani_Inscriptions | web_fetch | Primary stone inscriptions — see section 1. |

## Source table — modern nikāyas (section 3 of 5)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| siam_nikaya | https://en.wikipedia.org/wiki/Siam_Nikaya | web_fetch | 20 July 1753 is precise (chronicled, with Kirti Śrī Rājasiṁha royal order and *Sangharājasādhucariyāva* biography of Saraṇaṅkara). Hard to overturn. |
| amarapura_nikaya | https://en.wikipedia.org/wiki/Amarapura_Nik%C4%81ya | web_search (Gemini) | Ordination year varies (1800 / 1801 depending on source); formal founding at Balapitiya 1803 is standard. Caste-breaking narrative is well-attested. |
| ramanna_nikaya | https://en.wikipedia.org/wiki/R%C4%81ma%C3%B1%C3%B1a_Nik%C4%81ya | web_search (Gemini) | 18 Aug 1862 return and 12 June 1864 Mahamodara ordination are chronicled with specific dates (ramannanikaya.org primary). |
| amarapura_ramanna_nikaya | https://discourse.suttacentral.net/t/amarapura-and-ramayana-sects-unite-in-historic-move/13588 | web_search (Gemini) | August 2019 merger has press coverage and Government of Sri Lanka gazette; well-documented. |
| thudhamma_gaing | https://en.wikipedia.org/wiki/Thudhamma_Gaing | web_search (Gemini) | The Thudhamma Council institution is clearly Bodawpaya's; whether to date "founding" to 1783, 1784 or earlier *Ayon/Atin* arbitration varies by historian. |
| shwegyin_nikaya | https://en.wikipedia.org/wiki/Shwekyin_Nik%C4%81ya | web_search (Gemini) | 1860-61 split under Mindon well-attested; exact first-Vinayakamma date varies. |
| dhammayuttika_thai | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | 1833 start-of-reform standard; 1836 Wat Bowonniwet base-year standard; 1902 legal recognition is primary (Rama V gazette). |
| maha_nikaya_thai | https://www.abhayagiri.org/th/reflections/770-the-mahanikaya-and-dhammayut-nikaya | web_search (Gemini) | "Mahā Nikāya" as a formal legal name is 1902; as living tradition it is continuous from Ayutthaya / Sukhothai. The y0=1902 encodes the legal-name event, not the practice. |
| mohanikay_cambodia | https://en.wikipedia.org/wiki/History_of_Buddhism_in_Cambodia | web_search (Gemini) | Null-dated: continuous tradition without a single "founding" moment. |
| thommayut_cambodia | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | 1855 Maha Pan invitation under Norodom is well-attested; see also Ian Harris, *Cambodian Buddhism*. |

## Source table — modern nikāyas (continued, section 3b)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| mahanikay_laos | https://en.wikipedia.org/wiki/Buddhism_in_Laos | web_search (Gemini) | Null-plausible: continuous from Lan Xang 1353; 1353 is a conservative anchor. |
| thammayut_laos | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | The Dhammayuttika Wikipedia lede explicitly names Thailand, Cambodia and Burma — Laos spread is only stated in secondary Gemini synthesis. ⟨བརྟག⟩ marks this. Needs primary (Lao Buddhist Fellowship, or Ivarsson 2008 *Creating Laos*) to firm up. |
| thai_forest_tradition | https://en.wikipedia.org/wiki/Thai_Forest_Tradition | web_search (Gemini) | ~1900 is conventional (Ajahn Sao ordained 1879, Ajahn Mun 1893, wandering period 1890s-1910s); exact "founding year" is a modern historiographic convention. |
| ajahn_chah_lineage | https://en.wikipedia.org/wiki/Forest_Tradition_of_Ajahn_Chah | web_search (Gemini) | 1954 Wat Nong Pah Pong founding is well-attested on English Wikipedia and Ajahn Chah hagiography. |
| mahasi_sasana_yeiktha | https://en.wikipedia.org/wiki/Mahasi_Sayadaw | web_search (Gemini) | 1947 Yangon arrival under PM U Nu's invitation is standard biographical fact. |
| western_forest_sangha | https://amaravati.org/biographies/ajahn-sumedho/ | web_search (Gemini) | 1977 UK invitation / Sumedho stays / 1979 Cittaviveka / 1984 Amaravati — all primary on amaravati.org. |

## Source table — key persons (section 4 of 5)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| person_mahinda | https://en.wikipedia.org/wiki/Mahinda_(Buddhist_monk) | web_search (Gemini) | Dates c.285-205 BCE are chronicle-tradition estimates (Dīpavaṃsa/Mahāvaṃsa); ⟨བརྟག⟩. |
| person_buddhaghosa | https://www.britannica.com/topic/Visuddhimagga | web_search (Gemini) | Floruit 5th c. CE is secure; birth/death years are tradition. ⟨བརྟག⟩. |
| person_vijayabahu_i | https://en.wikipedia.org/wiki/Vijayabahu_I | web_search (Gemini) | Reign 1055-1110 and 1070 Chola expulsion well-attested; Burmese-restoration mission date (1070-1071) is chronicle-based. |
| person_shin_arahan | https://en.wikipedia.org/wiki/Shin_Arahan | web_fetch | Dates c.1034-1115 from Burmese chronicles; some modern scholars (e.g. Aung-Thwin) question whether Shin Arahan is a single historical figure vs. composite. |
| person_chapata | https://www.buddhanet.net/e-learning/dharmadata/fdd71/ | web_search (Gemini) | Floruit well-attested; birth/death years not confidently extracted this session. |
| person_parakramabahu_i | https://en.wikipedia.org/wiki/Parakramabahu_I | web_search (Gemini) | 1123-1186 reign 1153-1186 well-documented epigraphically (Polonnaruwa inscriptions). |
| person_kassapa_udumbaragiri | https://en.wikipedia.org/wiki/Parakramabahu_I | web_search (Gemini) | Dates unknown ⟨བརྟག⟩; role in 1165 reform is chronicle-attested. |
| person_sumana_thera | https://pathsunwritten.com/ancient-lamphun/ | web_search (Gemini) | Dates unknown ⟨བརྟག⟩; both Sukhothai (1331) and Lan Na (1369) activity are chronicle-based. |

## Source table — key persons (continued, section 4b)

| id | source URL | fetched via | what would overturn this |
|---|---|---|---|
| person_dhammaceti | https://en.wikipedia.org/wiki/Kalyani_Inscriptions | web_fetch | Reign 1471-1492 secure; Kalyāṇī reform 1476-1479 is epigraphic (primary). |
| person_weliwita_saranankara | https://en.wikipedia.org/wiki/Siam_Nikaya | web_fetch | Dates 1698-1778 are standard in Sri Lankan Buddhist historiography. |
| person_welitara_nyanavimala | https://en.wikipedia.org/wiki/Amarapura_Nik%C4%81ya | web_search (Gemini) | Birth/death years not confirmed this session; role as founder-of-mission is standard. |
| person_bodawpaya | https://en.wikipedia.org/wiki/Bodawpaya | web_search (Gemini) | 1745-1819 (reign 1782-1819) well-documented; 1783 Thudhamma Council founding year is historian's conventional date, not a single edict. ⟨བརྟག⟩. |
| person_ambagahawatta | https://www.lankapradeepa.com/2023/02/ambagahawatte-indrasabhawara-gnanasami.html | web_search (Gemini) | 1830 birth / 1886 death / 1860 Mandalay / 1862 return / 1864 Mahamodara all chronicled with specific dates. |
| person_u_jagara | https://en.wikipedia.org/wiki/Shwekyin_Nik%C4%81ya | web_search (Gemini) | "U Jāgara" is the standard name; birth/death years not confirmed this session. ⟨བརྟག⟩. |
| person_mongkut | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | 1804-1868, reign 1851-1868 secure (Chakri dynasty records). |
| person_maha_pan | https://en.wikipedia.org/wiki/Dhammayuttika_Nikaya | web_fetch | Dates unknown ⟨བརྟག⟩; 1855 mission and first-Sangharāja role well-attested. |
| person_chuon_nath | https://en.wikipedia.org/wiki/Chuon_Nath | web_search (Gemini) | 1883-1969 secure; career extensively documented. |
| person_ajahn_mun | https://en.wikipedia.org/wiki/Ajahn_Mun | web_search (Gemini) | 1870-1949 standard; 1893 Thammayut ordination and discipleship under Ajahn Sao well-documented. |
| person_ajahn_chah | https://en.wikipedia.org/wiki/Forest_Tradition_of_Ajahn_Chah | web_search (Gemini) | 1918-1992; 1954 founding of Wat Nong Pah Pong well-documented. |
| person_ajahn_sumedho | https://amaravati.org/biographies/ajahn-sumedho/ | web_search (Gemini) | b.1934 and 1977 UK invitation / 1984 Amaravati — primary on Amaravati website. |
| person_mahasi_sayadaw | https://en.wikipedia.org/wiki/Mahasi_Sayadaw | web_search (Gemini) | 1904-1982 and 1947 Yangon arrival well-attested. |
| person_mingun_jetavan | https://en.wikipedia.org/wiki/Mahasi_Sayadaw | web_search (Gemini) | 1868-1955 standard; forest-lineage chain to Aletawya/Thelon ⟨བརྟག⟩ (Burmese-only sources). |

## Edge-level source coverage (section 5 of 5 — compact)

All 58 edges in `edges.jsonl` carry a `basis` field restating the single-sentence event that justifies the edge. The sources for those events are the same URLs as the `from`/`to` nodes (per the tables above). Specifically:

* **Ordination edges** (20): sourced primarily to Wikipedia pages for Siam Nikaya, Amarapura Nikāya, Rāmañña Nikāya, Dhammayuttika Nikaya, Shin Arahan, Vijayabahu I, Mahinda, Kalyani Inscriptions, Fa Ngum, Mahasi Sayadaw, Forest Tradition of Ajahn Chah, Pathsunwritten (Lamphun / Sumana).
* **Council edges** (6): Fifth Buddhist council, Sixth Buddhist council Wikipedia pages.
* **Reform edges** (28): Parakramabahu I, Dimbulagala Raja Maha Vihara, Kalyani Inscriptions, Bodawpaya, Thudhamma Gaing, Shwekyin Nikāya, Dhammayuttika Nikaya, Sangha-reunification 2019 (SuttaCentral), Mahasi Sayadaw, Chuon Nath, Bhikkhuni revival (Buddhist Inquiry), Amaravati.
* **Text edges** (4): Pali Canon (Aluvihāra), Visuddhimagga (Britannica), Kalyani Inscriptions, Sixth Council CSCD.

---

## Gaps and known uncertainties

1. **Thammayut-Laos.** The spread of Dhammayuttika from Siam into southern Laos (Champassak / Pakse) in the late 19th c. is only in secondary Gemini synthesis; the fetched Dhammayuttika Wikipedia lede names Thailand, Cambodia and Burma but not Laos explicitly. Node `thammayut_laos` has null dates and ⟨བརྟག⟩. Needs Grant Evans / Søren Ivarsson primary citation.
2. **Early Bagan Theravāda.** The Thaton→Pagan monocausal narrative (via Shin Arahan / 1057 conquest) is contested in modern scholarship (Luce, Aung-Thwin). The dataset records the chronicle tradition but a `reform` edge from an earlier Mon / Pyu Theravāda layer is deliberately omitted pending sourced evidence.
3. **Udumbaragiri / Dimbulagala founding.** Dimbulagala as a hermitage predates the 12th-c reform role (back to Paṇḍukābhaya in *Mahāvaṃsa*); y0=1100 encodes the reform-era active period, not first use.
4. **Dates for persons without confirmed vital years.** Nine persons carry y0=null or y1=null (Chapaṭa, Kassapa of Udumbaragiri, Sumana, Welitara, U Jagara, Maha Pan). These are flagged ⟨བརྟག⟩ in `note_zh`.
5. **Vinaya-validity of the 1996-1998 bhikkhunī revival.** Still disputed between progressive Theravāda scholars (Anālayo, Bodhi, Sujato) and conservative Mahāthera councils in Thailand/Myanmar. Encoded as a `reform` council edge from Mahāvihāra, which captures the lineage-revival-attempt without taking a Vinaya position.
6. **No Dhammakāya node.** The 20th-c. Thai Dhammakāya movement is institutionally Mahā Nikāya but doctrinally distinct; omitted because no single-URL fetch this session covered it to sourcing standard.
7. **No early-Pyu / Tibeto-Burman Theravāda nodes.** Out of scope given 60-web-call budget.
8. **Śāstra / commentary transmission (Anuruddha's Abhidhammatthasaṅgaha, sub-commentaries) are not nodes.** They are implicit in `person_buddhaghosa` + `text` edge only.
9. **Ordination-lineage of modern Myanmar vipassanā teachers (Ledi, Mogok, S.N. Goenka).** Ledi/Mogok/Goenka are out of scope here; only Mahāsī-Mingun arc is encoded.
10. **Human review required.** Every row is `status:"machine"`. No row should be cited externally without a Buddhist-studies reviewer confirming against primary chronicles (*Mahāvaṃsa, Cūḷavaṃsa, Sāsanavaṃsa, Thūpavaṃsa, Jinakālamālī*, Kalyāṇī inscriptions, Thai royal chronicles, Lao *Nithan Khun Borom*).

---

## License

CC BY-SA 4.0 (Sarasvatī archive default). Attribution: *Sarasvatī Archive — Theravāda / Pali+SEA lineage dataset, machine-drafted 2026-12-27, pending human review*.
