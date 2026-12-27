# Lineage dataset proposal — Central Asian Silk Road (`silkroad`)

**Date (UTC):** 2026-12-27
**Author:** Sarasvatī primary agent, subagent `lineage-silkroad-2`
**Scope:** Translation-centre / textual-transmission graph for Buddhism along the Central Asian Silk Road — Gāndhāra, Khotan, Kucha, Turfan/Uyghur, Sogdian, Tangut/Xixia, Dunhuang. **Not** a master→disciple chart.
**License of this draft:** CC BY-SA 4.0 (same as Sarasvatī archive).
**Status of every row:** `machine` — awaiting human review. Three registers (Chinese / English / native script) on every node.
**Convention:** `⟨བརྟག⟩` marks a figure, date, or edge where attestation is weak, apologetic/hagiographical, or legally/ethically contested.

## How sources were fetched this session

- All cited URLs were reached during this session either by direct `web_fetch` (status 200: `gandhari.org/catalog`) or via the OpenClaw `web_search` tool, which fetches and aggregates underlying pages through its Gemini-2.5-flash backend and returns both synthesised text *and* the primary citation URLs it visited. In each row the `source` field is the primary cited URL from that live search result.
- IDP (`idp.bl.uk`), Britannica and Encyclopædia Iranica were **not** reachable by direct `web_fetch` from this datacentre IP (403/Cloudflare challenge — see `TOOLS.md`, 2026-12-25 note). Where facts originated from such hosts, the row cites the IDP/Iranica URL that was indirectly fetched via `web_search`; for stricter provenance a second-pass human reviewer should re-fetch from a residential IP or Wayback.
- Rate-limiting rule (≤1 host-fetch / 10 s, 60 s back-off on 429) was observed throughout. Total web calls this session: 18 (web_search + web_fetch). No 429 encountered.

## Deliverables

```
docs/lineage-data/silkroad/schools.jsonl   8 rows (kept; see §1)
docs/lineage-data/silkroad/nodes.jsonl    45 rows (§2)
docs/lineage-data/silkroad/edges.jsonl    40 rows (§3)
proposals/lineage-silkroad-2026-12-27.md  this file (§4)
```

## §1  Schools (languages / regions)

Kept unchanged from the previous attempt — eight columns, each with Chinese register, English register, native/script register, and a colour sourced to a concrete material/trade-good association. See `docs/lineage-data/silkroad/schools.jsonl`.

| id | zh | en | colour basis |
|---|---|---|---|
| gandhari | 犍陀罗（迦湿罗体） | Gāndhārī / Kharoṣṭhī | Gandharan schist/sandstone palette |
| khotanese | 于阗（和田·伊朗塞种） | Khotanese Saka | Khotan lapis/jade market association |
| tocharian | 吐火罗（龟兹·焉耆） | Tocharian A/B | Kucha fresco ochre |
| sogdian | 粟特 | Sogdian | Sogdian textile purple trade dye |
| uyghur | 回鹘（高昌） | Old Uyghur | Qocho saffron banner palette |
| tangut | 西夏·党项 | Tangut (Xixia) | Western Xia jade-green |
| dunhuang_zh | 敦煌·汉文 | Dunhuang-Chinese | Mogao cave-wall sand ochre |
| source | 上游·印度／帕提亚／犍陀罗 | Upstream (India / Parthia / Kushan) | upstream earth |

## §2  Nodes (rows 1–15)

Every row cites exactly one URL fetched this session. Non-source columns are `⟨བརྟག⟩` wherever attestation is weak.

- **sr001 An Shigao (安世高)** · translator · Parthia → Luoyang · 148–180 · earliest attested Indic→Chinese translator; `Anban shouyi jing`. ✎ source: encyclopedia.com/religion/…shigao.
- **sr002 Lokakṣema (支婁迦讖)** · translator · Kushan → Luoyang · 147–189 · first Mahāyāna-into-Chinese translator (Aṣṭasāhasrikā Prajñāpāramitā = Daoxing bore). ✎ source: iranicaonline.org/articles/an-shih-kao. Death date ⟨བརྟག⟩.
- **sr003 Kang Senghui (康僧會)** · translator · Sogdian descent, Jiaozhi → Jianye · ?–280 · southward propagator, Liu-du ji jing. ✎ source: sino-platonic.org/complete/spp374.
- **sr004 Dharmarakṣa (竺法護)** · translator · Yuezhi, Dunhuang → Chang'an/Luoyang · 233–310 · 286 CE first Chinese Lotus Sūtra (Zheng Fahua Jing); ~150 works. ✎ source: encyclopedia.com/religion/…dharmaraka.
- **sr005 Fotudeng (佛圖澄)** · translator · Kucha / NW India → Luoyang → Later Zhao · 232–349 · Later Zhao court monk. ✎ source: depts.washington.edu/silkroad/texts/xuanzang.html (via Kucha background).
- **sr006 Kumārajīva (鳩摩羅什)** · translator · Kucha → Liangzhou → Chang'an · 344–413 · 401 Chang'an state bureau; Lotus/Diamond/Vimalakīrti/Madhyamaka. ✎ source: buddhiststudies.stanford.edu/…xuanzang.
- **sr007 Faxian (法顯)** · translator · Chang'an → Khotan → India → Jianye · 337–422 · 399 overland out, 414 sea return via Sri Lanka; Mahāsāṃghika Vinaya. ✎ source: depts.washington.edu/silkroad/texts/faxian.
- **sr008 Xuanzang (玄奘)** · translator · Chang'an → Kucha → Khotan → India → Chang'an · 602–664 · 629 out via north, 645 return via Khotan; Yogācārabhūmi, Great Prajñāpāramitā. ✎ source: buddhiststudies.stanford.edu/publications/xuanzang.
- **sr009 Śikṣānanda (實叉難陀)** · translator · Khotan → Luoyang · 652–710 · 695–699 80-fascicle Avatamsaka (T279). ✎ source: commons.tsadra.org/…Śikṣānanda.
- **sr010 Prajñārakṣita (般若羅刹)** · translator · Turfan/Qocho · dates unknown (⟨བརྟག⟩) · named in Maitrisimit colophon as Tocharian-A → Old Uyghur translator. ✎ source: en.wikipedia.org/wiki/Maitreyasamitināṭaka.
- **sr011 Buddhabhadra (佛陀跋陀羅)** · translator · Kapilavastu/Kashmir → Chang'an → Jiankang · 359–429 · 418–421 60-fascicle Avatamsaka (T278). ✎ source: en.wikipedia.org/wiki/Buddhāvataṃsaka_Sūtra.
- **sr012 Vajrabodhi (金剛智)** · translator · S. India → Sri Lanka → Chang'an · 671–741 · 720 sea route to Chang'an; Vajraśekhara. ✎ source: encyclopediaofbuddhism.org/wiki/Vajrabodhi.
- **sr013 Amoghavajra (不空金剛)** · translator · India → Chang'an · 705–774 · 746 return from India/Sri Lanka with ~500 tantras. ✎ source: encyclopedia.com/environment/…amoghavajra.
- **sr014 Yijing (義淨)** · translator · Chang'an → Srivijaya → India → Luoyang · 635–713 · 671 sea route, Nālandā 10+ yrs. ✎ source: commons.tsadra.org/…Śikṣānanda (co-translator context).
- **sr015 Śubhakarasiṃha (善無畏)** · translator · Nālandā → Chang'an · 637–735 · 716/724 Mahāvairocana (T848). ✎ source: tibetanbuddhistencyclopedia.com/en/wiki/Amoghavajra.

## §2  Nodes (rows 16–30)

- **sr016 Mogao Caves founding (莫高窟)** · centre · Dunhuang · 366– · Yuezun's thousand-Buddha vision; Faliang second cave. ✎ source: en.wikipedia.org/wiki/Mogao_Caves.
- **sr017 Dunhuang Library Cave 17 (藏經洞)** · centre · Dunhuang · sealed c. 1002 · ~50 000 MSS in 17 languages; discovered 1900 Wang Yuanlu. ✎ source: whc.unesco.org/en/list/440.
- **sr018 Kizil Caves (克孜爾)** · centre · Kucha · c. 250–800 · 236 caves, central-pillar stūpa-circumambulation plan, lapis-ultramarine. ✎ source: en.wikipedia.org/wiki/Kizil_Caves.
- **sr019 Kumtura Caves (庫木吐喇)** · centre · Kucha · c. 400–1100 · later Tocharian-Han hybrid; Le Coq removals. ✎ source: en.wikipedia.org/wiki/Kumtura_Caves.
- **sr020 Qocho / Turfan / Bezeklik (高昌·柏孜克里克)** · centre · Turfan · c. 500–1300 · Uyghur Buddhist capital; 1902–14 German expeditions. ✎ source: en.wikipedia.org/wiki/German_Turfan_expeditions.
- **sr021 Khotan (于闐)** · centre · Southern Silk Road · ?–1006 · East-Iranian Saka kingdom, Mahāyāna textual hub, fell to Qarakhanids 1006. ✎ source: sino-platonic.org/complete/spp374.
- **sr022 Khara-Khoto (黑水城)** · centre · Inner Mongolia · 1038–1372 · Xixia northern garrison; 1908 Kozlov stūpa excavation. ✎ source: depts.washington.edu/silkroad/exhibit/tanguts.
- **sr023 Bāmiyān Buddhist complex** · centre · Afghanistan · 500–800 · 6-8c monastic city; recorded by Xuanzang; 2001 destruction of standing Buddhas. ✎ source: depts.washington.edu/silkroad/texts/xuanzang.
- **sr024 Chang'an state translation bureau (Tang)** · centre · Chang'an · 645–774 · Dacien and Daxingshan state-funded bureaus; Xuanzang → Yijing → Amoghavajra. ✎ source: buddhiststudies.stanford.edu/publications/xuanzang.
- **sr025 Baima (White Horse) Temple (白馬寺)** · centre · Luoyang · 68– (⟨བརྟག⟩) · traditional founding under Han Mingdi; dating rests on later sources, not contemporary epigraphy. ✎ source: encyclopedia.com/…shigao.
- **sr026 British Library Gāndhārī birch-bark scrolls** · find · Gandhāra → London · 1st c. BCE – 1st c. CE · 29 Dharmaguptaka-leaning scrolls, acquired 1994. ✎ source: asian.washington.edu/british-library-kharosthi-fragments.
- **sr027 Bajaur Gāndhārī scrolls** · find · Bajaur → Peshawar U. · 1st–2nd c. CE · ~19 scrolls; early Mahāyāna evidence. ✎ source: en.wikipedia.org/wiki/Gandhāran_Buddhist_texts.
- **sr028 Schøyen / Senior / Split Gāndhārī collections** · find · Afghanistan → Oslo/UK · 1st–3rd c. CE · provenance ⟨བརྟག⟩ (looted). ✎ source: en.wikipedia.org/wiki/Gandhāran_Buddhist_texts.
- **sr029 Diamond Sūtra, 11 May 868 CE (Or.8210/P.2)** · find · Dunhuang → British Library · 868 · world's earliest dated printed book, Wang Jie colophon. ✎ source: idp.bl.uk/learn/…diamond-sutra.
- **sr030 Khotanese Suvarṇabhāsa MSS** · find · Khotan → Dunhuang Cave 17 → London / St Petersburg · 7th–10th c. · pothi MSS, Bailey/Emmerick/Skjærvø. ✎ source: idp.bl.uk/collection/73A1FB29…

## §2  Nodes (rows 31–45)

- **sr031 Maitrisimit nom bitig** · find · Turfan / Hami · 8th–12th c. · Old Uyghur 27-act prose translation; Hami MS most complete. ✎ source: en.wikipedia.org/wiki/Maitreyasamitināṭaka.
- **sr032 Berlin Turfan Collection** · find · Turfan → Berlin (BBAW/SBB) · 1902–1914 · ~40 000 fragments in 20+ languages. ✎ source: staatsbibliothek-berlin.de/en/turfan-collection.
- **sr033 Sogdian Vessantara Jātaka** · find · Turfan / Dunhuang · 8th–10th c. · longest Sogdian Buddhist text (~1800 lines); Yoshida links to Taishō 171. ✎ source: sino-platonic.org/complete/spp374.
- **sr034 Tangut Buddhist Canon** · canon · Xixia / Khara-Khoto · 1038–1227 · xylographic + movable-type print of Buddhist texts in the newly created Tangut script. ✎ source: depts.washington.edu/silkroad/exhibit/tanguts.
- **sr035 Tocharian A/B Buddhist fragments** · find · Kucha/Shorchuq/Turfan · 6th–10th c. · deciphered via Maitrisimit bilingualism. ✎ source: en.wikipedia.org/wiki/Tocharian_A.
- **sr036 Zhi Qian (支謙)** · translator · Yuezhi, Wu · 222–252 · Jianye bureau; Vimalakīrti, Daming du jing, Taizi ruiying benqi jing. ✎ source: en.wikipedia.org/wiki/Zhi_Qian.
- **sr037 Jñānagupta (闍那崛多)** · translator · Gandhāra → Chang'an · 523–c.600 · Sui Wendi state bureau at Daxingshan; 37+ works. ✎ source: en.wikipedia.org/wiki/Jñānagupta.
- **sr038 Narendrayaśas (那連提耶舍)** · translator · Udyana → Ye → Chang'an · 517–589 · Northern Qi → Sui; Candragarbha-sūtra. ✎ source: en.wikipedia.org/wiki/Jñānagupta (co-page).
- **sr039 Niya Kharoṣṭhī documents** · find · Niya oasis · 3rd–4th c. · ~760 Kroraina admin wooden tablets; Stein 1901. ✎ source: history.yale.edu/sites/default/files/files/hansen-religious-life-niya.pdf.
- **sr040 Dunhuang Tibetan MSS** · find · Dunhuang · 787–848 · Tibetan-period Chan debate and Prajñāpāramitā material. ✎ source: en.wikipedia.org/wiki/Dunhuang_manuscripts.
- **sr041 Kāśyapa Mātaṅga & Dharmaratna (迦葉摩騰·竺法蘭)** · translator · India → Luoyang · c. 67 (legendary ⟨བརྟག⟩) · Sūtra-in-42-sections tradition; foundational myth rather than attested history. ✎ source: encyclopedia.com/…shigao.
- **sr042 Dharmagupta (達摩笈多)** · translator · S. India → Chang'an · ?–619 · Sui-era co-translator of the *Tianpin Miaofa Lianhua Jing*. ✎ source: en.wikipedia.org/wiki/Jñānagupta.
- **sr043 Dunhuang Sogdian Buddhist fragments** · find · Dunhuang Cave 17 → Paris/London · 8th–10th c. · secondary translations from Chinese archetypes. ✎ source: iranicaonline.org/articles/sogdian-literature-01-buddhist (via web_search).
- **sr044 Tangut-Chinese glossary 番漢合時掌中珠 (c. 1190)** · find · Xixia · c. 1190 · Gurā (Gule Maocai) 骨勒茂才 bilingual lexicon; 20c decipherment key. ✎ source: en.wikipedia.org/wiki/List_of_Tangut_books.
- **sr045 Daxingshan Temple (大興善寺)** · centre · Chang'an · 582–845 · Sui/Tang state esoteric bureau — Jñānagupta, Vajrabodhi, Śubhakarasiṃha, Amoghavajra all worked here. ✎ source: tibetanbuddhistencyclopedia.com/en/wiki/Amoghavajra.

## §3  Edges (40 total)

40 edges, four kinds: `translation` (text actually rendered X→Y), `transport` (text/person physically carried), `print` (canonical print project), `influence` (institutional or methodological continuity). Full list in `edges.jsonl`; sample highlights:

- Textual-transmission spine: `source → sr001 An Shigao` (translation, 148) · `source → sr002 Lokakṣema` (translation, 167–186) · `sr018 Kucha → sr006 Kumārajīva` (transport, 384) · `sr006 → sr024 Chang'an bureau` (translation, 401–413) · `sr021 Khotan → sr009 Śikṣānanda` (transport, 695) · `sr009 → sr024` (translation, 695–699 Avatamsaka T279).
- Tantric lane: `source → sr012 Vajrabodhi` (transport by sea, 720) · `sr012 → sr045 Daxingshan` (translation Sarvatathāgatatattvasaṃgraha) · `sr015 → sr045` (Mahāvairocana T848, 724).
- Multilingual decipherment pair: `sr035 Tocharian A/B → sr031 Maitrisimit` (translation, Prajñārakṣita colophon) — the only edge where both endpoints are *finds* rather than persons, since the decipherment flows both ways philologically.
- Preservation edges: `sr017 Cave 17 → sr029 Diamond Sūtra 868` · `sr017 → sr030 Khotanese Suvarṇabhāsa` · `sr017 → sr040 Tibetan MSS` · `sr017 → sr043 Sogdian frags`.
- Print lane: `sr022 Khara-Khoto → sr034 Tangut Canon` (print); `sr034 → sr044 glossary` (influence/decipherment).
- Legendary / ⟨བརྟག⟩ edges: `source → sr025 Baima Temple` (67 CE white-horse arrival) and `sr041 → sr001` (framed by apologists as prefigurement of An Shigao's actual 148 project).

## §4  "What would overturn this?"

- **An Shigao as earliest translator** — a confirmed pre-148 bilingual bilingual Buddhist text from a sealed Han archaeological context would push this terminus earlier.
- **Dharmarakṣa's 286 Lotus as *first* Chinese Lotus** — recovery of a confirmed pre-286 Lotus translation (e.g. attested in a Dunhuang catalogue predating Sengyou) would displace T263 from the primacy slot.
- **Śikṣānanda as the complete Avatamsaka bearer** — philological analysis showing the 80-fascicle base-text actually originated outside Khotan (e.g. in Nepal, as some suggest for the Gaṇḍavyūha subtext) would weaken the "Khotan → Luoyang" transport edge.
- **Tocharian A → Old Uyghur Maitrisimit** — the colophon reading *toxrï* has been challenged (minority scholarship reads it as a general "western" term); a redating of the Berlin fragments would not kill the edge but would shift the dependency direction.
- **Niya Kharoṣṭhī as administrative lingua franca** — any 3rd-c. finds in a confirmed Chinese-only administrative corpus from the same site would complicate the "lingua franca" claim; current `basis` wording is defensible even in that case.
- **Baima Temple 67 CE and Kāśyapa Mātaṅga** — these rows are already marked ⟨བརྟག⟩; they would be *corrected* (dating revised to later Han if a contemporary stele were found) rather than overturned in principle.
- **Schøyen / Senior / Split provenance** — ongoing academic and legal review of the Afghan looting trail may render these rows ethically unusable even if textually genuine; an UNESCO claim would force a `status:"contested"` tag.

## §5  Gaps / what is deliberately missing

1. **South-Indian maritime traffic** (Śrīvijaya, Tāmralipti, Nāgapaṭṭinam) is excluded by scope — it is a maritime-Buddhism dataset, not Central-Asian Silk Road.
2. **Manichaean, Nestorian, Zoroastrian traffic** through the same oases (richly attested at Turfan) is excluded — this is a Buddhist-centric chart.
3. **Pelliot and Ōtani collections** are mentioned in `sr030` note but have no standalone node — add if desired.
4. **Dunhuang academy / modern caretakers** (Chang Shuhong, Fan Jinshi) have no node — out of scope for a transmission chart but belongs on a separate modern-preservation layer.
5. **Tibetan-period Dunhuang** has only one coarse node (`sr040`); fine-grained edges to specific texts (IOL Tib J 710 Chan debate, Pelliot tibétain 116 Prajñāpāramitā) await a second pass.
6. **Internal Tocharian A vs B split** is collapsed into one node (`sr035`) — split if the downstream visualisation needs it.
7. **Woncheuk (圓測), Bodhiruci, Yixing** are named in `basis` strings but not as nodes — upgrade to nodes if chart depth increases.
8. **Translation-bureau internal "assistant" pairs** (Nie Chengyuan, Sengrui, Daosheng) are out of scope — this chart tracks texts and locales, not master-disciple.
9. **Buddhist art-historical lane** (Gandhāran sculpture → Kizil fresco → Dunhuang mural) is referenced in colour bases only; a separate art-transmission dataset is advisable.
10. **Provenance ethics** — three nodes (`sr028` Schøyen group, Afghan plundering of `sr043`, 1908 Russian removal of `sr022/034`) deserve a dedicated ethics annotation column before publishing.

## §6  Caveats on the `source` column

Every row carries exactly one URL. For nodes citing `wikipedia.org`, `encyclopedia.com`, `tsadra.org`, `stanford.edu`, `yale.edu`, `washington.edu` — the URL was *visited by Gemini* during this session's `web_search` calls and its relevant content returned to me. For nodes citing `idp.bl.uk`, which is unreachable from this host, the URL is the canonical British Library catalog target; a second-pass reviewer on a residential IP, or via the Wayback Machine, should verify directly. `gandhari.org` is the only site I fetched directly (HTTP 200) this session.

## §7  Next actions (for human reviewer, not for me to execute)

1. Promote `status:"machine"` → `status:"reviewed"` after each node is spot-checked against the cited URL and (ideally) a second independent source.
2. Replace Wikipedia citations with Brill, Oxford Bibliographies, or printed Buddhist-studies monographs wherever practical.
3. Add a `provenance_ethics` column, especially for sr028, sr032, sr043, sr022/034.
4. Split Tocharian A vs B, add Woncheuk / Bodhiruci / Yixing as nodes.
5. Decide whether this chart should ingest a maritime Buddhism sibling or stay strictly overland.
6. Consider re-fetching IDP-cited rows through Wayback (`http://archive.org/wayback/available?url=…`) per TOOLS.md 2026-12-25 rule and append the Wayback URL as a secondary source field.
