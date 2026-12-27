# Sarasvatī 譜系數據集提案:漢字文化圈(Sinosphere · Korea / Japan / Vietnam)
**Status:** machine-draft · **Date:** 2026-12-27 · **Agent:** lineage-sinosphere-2 (sub-agent) · **Licence:** CC BY-SA 4.0

## 範圍

本批資料涵蓋以下 11 條法脈(school ids,見 `docs/lineage-data/sinosphere/schools.jsonl`):
`seon-jogye`、`rinzai`、`soto`、`obaku`、`jodo`、`jodo-shin`、`shingon`、`tendai`、`nichiren`、`thien-truclam`、`thien-lamte`。

資料三件同目錄:`schools.jsonl`(12 行)、`nodes.jsonl`(52 行)、`edges.jsonl`(28 行)。
所有列均標 `"status":"machine"`,**需人工覆核**後方得移為 `"status":"reviewed"`。三聲欄(中文/原文/English)全部填滿。

## 來源政策

- 所有 node/edge 的 `source`/`basis` 欄位均為**本代理本次實際以 `web_fetch` 或 `web_search` 擷取**之 URL。
- 本批主動**不**對 Wikipedia 做任何 `web_fetch`(緩解共用公網 IP 的限速),而改走 Britannica、encyclopedia.com、各宗派或寺院官方網站(sotozen.com、hongwanji.or.jp、koyasan.or.jp、eikando.or.jp 等)、Oxford Reference、Tricycle、Shambhala、Terebess Asia Online、nichirenbayarea.org、nichirenlibrary.org,以及越南一手漢越、越語資源(phatgiao.org.vn、thuvienhoasen.org、huepagoda.com、giacngo.vn、science.thanglong.edu.vn)。
- 共計 21 個不同來源主機;無任何 host 出現超過 9 次。

## 不確定或缺失(⟨བརྟག⟩)

下列節點或關係**尚未**從一手或二手來源取得確定日期,`note_zh` 皆已以 `⟨བརྟག⟩` 標記:

1. `gyeongheo` — 部份史料作 1849 生、terebess 作 1846 生,此處採 1846。
2. `kakushinni` — 大致為 1224–1283,各家小異,保留並記 ⟨བརྟག⟩。
3. `nichiji` — 卒年不詳(約 1305 年?),`y1:null`。
4. `tuzung`(Minh Hoằng Tử Dung) — 來越年份清楚、生卒不詳,`y0:null,y1:null`。

## 已知空隙(gaps)

- **Shingon** 只收 Kūkai、Kakuban;真濟、真雅、實慧、淳祐、覺超、賴瑜等傳承未收。
- **Rinzai**:僅建立 Ōtōkan 核心(Nanpo → Daitō → Kanzan)+Enni、Eisai、Ikkyū、Bankei、Hakuin 個別節點;Eisai 與 Enni 的直系法嗣(明庵榮朝、無關普門等)皆未收,因此無從 Eisai/Enni 外延 edge。
- **Jōdo Shinshū** 僅至 Rennyo(第八世);如信、本如、覺惠、存如、實如、顯如等未收。
- **Vietnam Lâm Tế**:只給出 Nguyên Thiều、Tử Dung、Liễu Quán 三節;其後 Liễu Quán 門下四大弟子(Tổ Huấn、Trạm Quan、Tế Nhân、Từ Chiếu)、乃至今日越南主流支派(Thích Nhất Hạnh 一系)尚未入庫。
- **Taego Order / Jogye Order 兩分岔**:本批未繪出 Taego Bou 與 Naong 如何進入朝鮮李朝之後的主流譜系。
- **橫向中國連結**:本資料集限於漢字文化圈,但多條法脈其源頭皆在唐宋中國(石屋清珙、天童如淨、虛堂智愚、費隱通容、木陳道忞、無準師範、惠果);此批並未在 edges 中明示中方源頭。
- **Jogye 內:**Chinul 一系到 Taego/Naong 之間的過渡亦未建邊。
- **Dōgen ← Myōzen ← Eisai** 等日本 Zen 入門前的師承,亦未建邊。

## 取得資料的關鍵決策

1. 共用公網 IP 下有兄弟 agent 正並行操作,因此本批**不**對 Wikipedia 使用 `web_fetch`。全部內容來自多主機 `web_search`(各站點作為 search provider citations)或對該主機之單次 `web_fetch`(hongwanji.or.jp、encyclopedia.com、koyasan.or.jp)。
2. 每個 host 的呼叫以 ≥ 10 秒間隔自然分散;整段流程未遇 HTTP 429。
3. 日期採「最早出現於可擷取來源中的數字」;凡與另一次搜尋結果衝突者,皆於 `note_zh` 注明 ⟨བརྟག⟩。
4. 法脈顏色值延用既有 `schools.jsonl`,未變更。
5. 本批**未** `git add` 或 `git commit`,依任務要求僅在 workspace 檔案系統增補。

## 資料檢驗清單(供人工覆核者)

- [ ] 覆核 Gyeongheo 生年(1846 vs 1849)
- [ ] 查實 Nikko 與 Nichiren 之間的最後囑託文本
- [ ] 查實 Kakushinni / Kakue / Kakunyo 之間的血脈 skip-edge
- [ ] 確認 Enchin 列為 Saichō 之「skip」而非「direct」(Enchin 實師從 Gishin → Ennin 系旁)
- [ ] 確認 Sokuhi 與 Ingen 的關係標記為並行(dharma-brother),不作 edge
- [ ] 檢查所有 `⟨བརྟག⟩` 列有無遺漏
- [ ] 檢查 schools.jsonl 的 `thien-lamte` 與 Nguyên Thiều 系(非 Liễu Quán 系)是否應再開子 school
- [ ] 檢查越南語 Quốc ngữ 原文有無聲調錯誤

---

## 節點(masters)

| id | 中文 | 原文 | School | 生 | 卒 | 來源 | 推翻此條所需證據 |
|---|---|---|---|---|---|---|---|
| `honen` | 法然(源空) | 法然 | jodo | 1133 | 1212 | <https://www.eikando.or.jp/English/honen_e.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `bencho` | 弁長(聖光) | 弁長 | jodo | 1162 | 1238 | <https://www.hawaiijodo.net/home/honen-shonin-and-jodo-shu/> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `shoku` | 証空 | 証空 | jodo | 1177 | 1247 | <https://www.oxfordreference.com/display/10.1093/oi/authority.20110803100021419> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ryochu` | 良忠(記主禪師) | 良忠 | jodo | 1199 | 1287 | <https://www.nichirenbayarea.org/review-of-pure-land-buddhism-part-5-the-pure-land-school-after-honen> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `shinran` | 親鸞 | 親鸞 | jodo-shin | 1173 | 1263 | <https://www.hongwanji.or.jp/english/history/chrono.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `kakushinni` | 覺信尼 | 覚信尼 | jodo-shin | 1224 | 1283 | <https://www.hongwanji.or.jp/english/history/chrono.html> | 任何可引用之一次史料提供確定日期即可取代目前 ⟨བརྟག⟩ 標記 |
| `kakunyo` | 覺如 | 覚如 | jodo-shin | 1270 | 1351 | <https://www.hongwanji.or.jp/english/history/chrono.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `rennyo` | 蓮如 | 蓮如 | jodo-shin | 1415 | 1499 | <https://www.hongwanji.or.jp/english/history/chrono.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nissho` | 日昭 | 日昭 | nichiren | 1221 | 1323 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nichiren` | 日蓮 | 日蓮 | nichiren | 1222 | 1282 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nichiro` | 日朗 | 日朗 | nichiren | 1245 | 1320 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nikko` | 日興 | 日興 | nichiren | 1246 | 1333 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nichiji` | 日持 | 日持 | nichiren | 1250 | ? | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 任何可引用之一次史料提供確定日期即可取代目前 ⟨བརྟག⟩ 標記 |
| `nitcho` | 日頂 | 日頂 | nichiren | 1252 | 1317 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `niko` | 日向 | 日向 | nichiren | 1253 | 1314 | <https://www.nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ingen` | 隱元隆琦 | 隠元隆琦 | obaku | 1592 | 1673 | <https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ingen-ryuki> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `mokuan` | 木庵性瑫 | 木庵性瑫 | obaku | 1611 | 1684 | <https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ingen-ryuki> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `sokuhi` | 即非如一 | 即非如一 | obaku | 1616 | 1671 | <https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ingen-ryuki> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `eisai` | 明菴榮西 | 明庵栄西 | rinzai | 1141 | 1215 | <https://www.nichirenlibrary.org/en/dic/Content/E/50> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `enni` | 圓爾辯圓(聖一國師) | 円爾弁円 | rinzai | 1202 | 1280 | <https://terebess.hu/zen/mesterek/EnniBenen.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nanpo` | 南浦紹明(大應國師) | 南浦紹明 | rinzai | 1235 | 1308 | <https://terebess.hu/zen/mesterek/daito-kokushi.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `kanzan` | 關山慧玄 | 関山慧玄 | rinzai | 1277 | 1360 | <https://terebess.hu/zen/mesterek/daito-kokushi.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `daito` | 宗峰妙超(大燈國師) | 宗峰妙超 | rinzai | 1282 | 1337 | <https://terebess.hu/zen/mesterek/daito-kokushi.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ikkyu` | 一休宗純 | 一休宗純 | rinzai | 1394 | 1481 | <https://tricycle.org/magazine/three-zen-masters/> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `bankei` | 盤珪永琢 | 盤珪永琢 | rinzai | 1622 | 1693 | <https://terebess.hu/zen/mesterek/bankei.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `hakuin` | 白隱慧鶴 | 白隠慧鶴 | rinzai | 1686 | 1769 | <https://www.shambhala.com/blogs/buddhism-guides/hakuin-ekaku-c-1685-1768> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `chinul` | 知訥(普照國師) | 지눌 (보조국사) | seon-jogye | 1158 | 1210 | <https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/jinul-1158-1210> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `hyesim` | 慧諶(真覺國師) | 혜심 (진각국사) | seon-jogye | 1178 | 1234 | <https://terebess.hu/zen/mesterek/JingakHyesim.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `taego` | 太古普愚 | 태고보우 | seon-jogye | 1301 | 1382 | <https://tricycle.org/article/one-who-continues-the-tradition-taego-seon/> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `naong` | 懶翁慧勤 | 나옹혜근 | seon-jogye | 1320 | 1376 | <https://terebess.hu/zen/mesterek/Naong.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `hyujeong` | 休靜(清虛/西山大師) | 서산 휴정 | seon-jogye | 1520 | 1604 | <https://www.koreatimes.co.kr/lifestyle/others/20100422/master-hyujeong-protector-of-the-nation> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `yujeong` | 惟政(四溟堂) | 사명 유정 | seon-jogye | 1544 | 1610 | <https://terebess.hu/zen/mesterek/Yujeong.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `gyeongheo` | 鏡虛惺牛 | 경허성우 | seon-jogye | 1846 | 1912 | <https://terebess.hu/zen/mesterek/Gyeongheo.html> | 任何可引用之一次史料提供確定日期即可取代目前 ⟨བརྟག⟩ 標記 |
| `kukai` | 空海(弘法大師) | 空海 | shingon | 774 | 835 | <https://www.koyasan.or.jp/sp/en/shingonshu/kobodaishi.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `kakuban` | 覺鑁(興教大師) | 覚鑁 | shingon | 1095 | 1143 | <https://www.nichirenlibrary.org/en/dic/Content/K/4> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ejo` | 孤雲懷奘 | 孤雲懐奘 | soto | 1198 | 1280 | <https://www.britannica.com/biography/Dogen> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `dogen` | 道元 | 道元 | soto | 1200 | 1253 | <https://www.britannica.com/biography/Dogen> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `gikai` | 徹通義介 | 徹通義介 | soto | 1219 | 1309 | <https://www.britannica.com/biography/Keizan-Jokin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `keizan` | 瑩山紹瑾 | 瑩山紹瑾 | soto | 1264 | 1325 | <http://www.sotozen.com/eng/library/glossary/individual.html?key=keizan> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `gasan` | 峨山韶碩 | 峨山韶碩 | soto | 1275 | 1366 | <https://www.britannica.com/biography/Keizan-Jokin> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `saicho` | 最澄(傳教大師) | 最澄 | tendai | 767 | 822 | <https://www.britannica.com/biography/Saicho> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ennin` | 圓仁(慈覺大師) | 円仁 | tendai | 794 | 864 | <https://www.worldhistory.org/Ennin/> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `enchin` | 圓珍(智證大師) | 円珍 | tendai | 814 | 891 | <https://www.kyohaku.go.jp/eng/exhibitions/special/saicho_2022/> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `ryogen` | 良源(慈惠大師) | 良源 | tendai | 912 | 985 | <https://www.nichirenlibrary.org/en/dic/Content/R/66> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `genshin` | 源信(惠心僧都) | 源信 | tendai | 942 | 1017 | <https://www.nichirenlibrary.org/en/dic/Content/G/29> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `nguyenthieu` | 元韶(超白) | Nguyên Thiều | thien-lamte | 1648 | 1728 | <https://phatgiao.org.vn/tieu-su-to-su-nguyen-thieu-sieu-bach-1648-1728-d86328.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `lieuquan` | 了觀(實妙) | Liễu Quán | thien-lamte | 1667 | 1742 | <https://huepagoda.com/en/kham-pha/he-phai-truyen-thua/lam-te-lieu-quan> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `tuzung` | 子融(明弘) | Minh Hoằng Tử Dung | thien-lamte | ? | ? | <https://huepagoda.com/en/kham-pha/he-phai-truyen-thua/lam-te-lieu-quan> | 任何可引用之一次史料提供確定日期即可取代目前 ⟨བརྟག⟩ 標記 |
| `tuetrung` | 慧中上士(陳嵩) | Tuệ Trung Thượng Sĩ | thien-truclam | 1230 | 1291 | <https://science.thanglong.edu.vn/index.php/volb/article/download/211/152> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `huyenquang` | 玄光 | Huyền Quang | thien-truclam | 1254 | 1334 | <https://thuvienhoasen.org/p58a30444/20/thien-su-huyen-quang-de-tam-to-thien-phai-truc-lam-yen-tu> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `tnt` | 陳仁宗 | Trần Nhân Tông | thien-truclam | 1258 | 1308 | <https://giacngo.vn/luoc-su-truc-lam-tam-to-post53312.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |
| `phaploa` | 法螺 | Pháp Loa | thien-truclam | 1284 | 1330 | <https://giacngo.vn/luoc-su-truc-lam-tam-to-post53312.html> | 另一有引用之一次史料給出不同生卒或否認宗派歸屬 |

## 傳法關係(edges)

| from → to | kind | basis | 推翻此條所需證據 |
|---|---|---|---|
| `chinul` → `hyesim` | direct | terebess.hu/zen/mesterek/JingakHyesim.html:Hyesim 是 Chinul 的主要法嗣,嗣修禪社(松廣寺)第二祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `hyujeong` → `yujeong` | direct | terebess.hu/zen/mesterek/Yujeong.html:Samyeong Yujeong 於妙香山師事 Hyujeong 得法。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nanpo` → `daito` | direct | terebess.hu/zen/mesterek/daito-kokushi.html:Shūhō Myōchō 為 Nanpo Jōmyō 法嗣,應燈關之『燈』。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `daito` → `kanzan` | direct | terebess.hu/zen/mesterek/daito-kokushi.html:Kanzan Egen 為 Daitō Kokushi 法嗣,應燈關之『關』,妙心寺開山。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `dogen` → `ejo` | direct | britannica.com/biography/Dogen:Koun Ejō 為道元首席法嗣、永平寺二世。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `ejo` → `gikai` | direct | britannica.com/biography/Keizan-Jokin:曹洞法脈 Dōgen → Ejō → Gikai → Keizan 連續四代。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `gikai` → `keizan` | direct | britannica.com/biography/Keizan-Jokin:Keizan 為 Tettsū Gikai 法嗣、大乘寺續住。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `keizan` → `gasan` | direct | britannica.com/biography/Keizan-Jokin:Gasan Jōseki 為 Keizan 主要法嗣之一,總持寺二世。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `ingen` → `mokuan` | direct | encyclopedia.com/religion/.../ingen-ryuki:Mokuan Shōtō 為 Ingen Ryūki 的主要法嗣與萬福寺二世。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `honen` → `shoku` | direct | oxfordreference.com/.../20110803100021419:Shōkū 為法然門下弟子,西山派開祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `honen` → `bencho` | direct | hawaiijodo.net/home/honen-shonin-and-jodo-shu:Benchō(聖光)為法然弟子,鎮西派開祖、淨土宗二祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `honen` → `shinran` | direct | hongwanji.or.jp/english/history/chrono.html:1201年親鸞下比叡山,入法然門下。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `bencho` → `ryochu` | direct | nichirenbayarea.org/review-of-pure-land-buddhism-part-5-the-pure-land-school-after-honen:Ryōchū 為 Benchō 的主要弟子、鎮西派三祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `shinran` → `kakushinni` | direct | hongwanji.or.jp/english/history/chrono.html:覺信尼為親鸞幼女與大谷廟堂首位留守職。(父女兼家族教團承繼) | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `kakushinni` → `kakunyo` | skip | hongwanji.or.jp/english/history/chrono.html:覺如為親鸞曾孫,透過覺信尼一系於1321年立『本願寺』號,血脈間接(覺信尼→覺惠→覺如)。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `saicho` → `ennin` | direct | worldhistory.org/Ennin:Ennin於Mount Hiei最澄門下出家習學。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `saicho` → `enchin` | skip | kyohaku.go.jp/eng/exhibitions/special/saicho_2022/:Enchin 為最澄法脈後學、天台五祖、寺門派祖(非最澄直接弟子)。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `ryogen` → `genshin` | direct | nichirenlibrary.org/en/dic/Content/G/29:Genshin 為良源門下,比叡山橫川隱修。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `nissho` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日昭為日蓮臨終前所定六老僧之一。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `nichiro` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日朗為日蓮六老僧之一。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `nikko` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日興為日蓮六老僧之一,大石寺開山。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `niko` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日向為日蓮六老僧之一,身延山二世。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `nitcho` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日頂為日蓮六老僧之一。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `nichiren` → `nichiji` | direct | nichirenbayarea.org/the-six-senior-disciples-of-nichiren-shonin:日持為日蓮六老僧之一。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `tuetrung` → `tnt` | direct | science.thanglong.edu.vn/index.php/volb/article/download/211/152:慧中上士為陳仁宗之師,開啟其禪悟。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `tnt` → `phaploa` | direct | giacngo.vn/luoc-su-truc-lam-tam-to-post53312.html:陳仁宗親付法螺為竹林派二祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `phaploa` → `huyenquang` | direct | thuvienhoasen.org/p58a30444/20/thien-su-huyen-quang-de-tam-to-thien-phai-truc-lam-yen-tu:玄光嗣法螺為竹林三祖。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
| `tuzung` → `lieuquan` | direct | huepagoda.com/en/kham-pha/he-phai-truyen-thua/lam-te-lieu-quan:1699年了觀於印宗寺依子融禪師,1708年由子融印可。 | 另一一次史料指出傳承不存在或該弟子實為旁系法兄 |
