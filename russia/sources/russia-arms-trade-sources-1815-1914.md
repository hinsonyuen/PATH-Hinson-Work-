# Russian sources for arms imports and exports, 1815–1914

Prepared 30 Nov 2026 for adding Russia to the Path dataset. It follows the China file ([china-arms-trade-sources-1815-1914.md](china-arms-trade-sources-1815-1914.md)): **the core sources are records created by Russian state institutions** (the customs administration, the War and Navy Ministries, the Senate's law collections). Sources created outside Russia are listed separately in section 7 as optional cross-checks, so you can leave them out as you did for China.

**About the links:** links marked ✔ were opened and matched to a catalog or data page on 30 Nov 2026. Links marked ◐ appeared in search results with a matching title but I couldn't open them (the Presidential Library blocks automated reading of its collection pages, and the National Electronic Library's pages failed to load). Nothing is marked as checked at page level: **I haven't opened any volume to confirm where the arms lines are.** Items with no mark are from general knowledge and need a catalog check before you rely on them.

---

## Summary: what to use for each year

| Years | Main document (Russian customs yearbook) | Country of origin / destination for arms? | Where to get it | Main problems |
|---|---|---|---|---|
| 1815–1823 | *Государственная внешняя торговля … года в разных ее видах* | No | Presidential Library collection ◐; 1814 volume on НЭБ ◐ | Alphabetical, unstructured commodity lists. European and Asian borders combined. Arms may simply be absent (see section 5 on bans). |
| 1824–1826 | Same title, now in four sections of about 100 items each | No | Same | Finland and Poland in separate tables. |
| 1827–1832 | Same | **Yes, European border only** (first country tables) | Same | Asian partners not broken down. |
| 1833–1850 | Same (from 1842: *… в разных ее видах за … год*) | Yes, European and Asian | Same | Poland outside the Russian customs line (separate tables to 1850). |
| 1851–1862 | *Государственная внешняя торговля в разных ее видах за … год* | Yes | Same | Poland inside the customs line from 1 Jan 1851, so a break in coverage. Crimean War (1853–56) blockade years. |
| 1863–1872 | Title changes: *Виды государственной внешней торговли* (1863–64), *Виды российской внешней торговли* (1865–66), *Виды внешней торговли России* (1867–69), *Обзор внешней торговли России* (1870–72). Two volumes (European incl. Finland, and Asian) from 1864. | Yes | Same | **Values for 1865–1871 are unreliable** (a failed "constant price" valuation). Use quantities. Central Asian trade drops out after Tashkent joins the customs line (1868). Berdan/Smith & Wesson purchases fall here (see section 4). |
| 1873–1881 | *Обзор внешней торговли России по Европейской и Азиатской границам за … год* | Yes | Presidential Library ◐ (1875 volume ✔ catalog record) | Fine for quantities. Russo-Turkish War 1877–78. |
| 1882–1893 | Same title | **Values by country per commodity were not published.** Quantities only, or totals by border. | Same, plus monthly/quarterly bulletins from 1884 (section 3) | The biggest gap for a commodity-by-country dataset. |
| 1894–1905 | Same title; commodity-by-country tables return | Yes | Same, plus **machine-readable files from 1896** (MSU, section 2) | Mosin rifles from Châtellerault (1890s) and warships built abroad (1898–1904) may not appear as trade. Russo-Japanese War 1904–05. The 1906 volume has comparative tables by country for 1827–1905. |
| 1906–1913 | Same title, under the 1903 tariff (in force 1906): about 1,200 import items | Yes | Same, plus MSU files | Finest commodity detail of the period. The best place to pilot the extraction. |
| 1914 | Same title, for 1914 (Petrograd, 1915) | Yes | Same, plus MSU files | War from August. Military purchases likely excluded or hidden. |

**Recommended pilot year: 1913** (or 1900). The 1903 tariff splits arms into many lines, the yearbook has commodity-by-country tables, and the MSU site has the whole year as a spreadsheet, so you can find the arms lines quickly before turning to the scans.

---

## What restricting to Russian records means for arms data

1. **One series covers the whole period.** Unlike China, Russia has an official annual trade yearbook from 1802 to 1915 with only one gap (1808–1811, before your period). Commodity detail and country tables vary a lot over time.
2. **State purchases are the big unknown.** Most of Russia's arms imports were state orders: rifles from the US in 1868–78, Mosin rifles from France in the 1890s, Krupp guns, and warships from American, French and German yards around 1900. Whether these passed through the customs statistics, and under which line, needs checking in each volume's introduction and notes. Expect a Japan-style problem: the largest purchases may sit outside the ordinary tables or not appear at all. The War and Navy Ministry records (section 4) are the Russian-side source for these.
3. **Russia was also an exporter**, mostly of state arms to the Balkans (Serbia, Montenegro, Bulgaria), Persia, Central Asia and later Abyssinia and Manchuria. Many transfers were gifts or loans between governments and won't be in trade statistics. The export file will probably be small but should be checked against the ministry records.
4. **The customs territory changes**: Finland had its own customs and statistics throughout; Poland joined only in 1851; Central Asia joined in stages (Tashkent 1868, Khiva and Bukhara 1895). Decide early how to treat these (see scope questions).

---

## 1. The annual customs yearbook (1802–1915): the core source

Published by the Commerce Collegium (from 1804), then the Department of Foreign Trade, and **from 1864 by the Department of Customs Duties (Департамент таможенных сборов) of the Ministry of Finance**. Title changes, from the MSU project's source note ✔ [hist.msu.ru/Dynamics/10text.htm](https://www.hist.msu.ru/Dynamics/10text.htm):

| Years covered | Title |
|---|---|
| 1812–1841 | *Государственная внешняя торговля … года в разных ее видах* |
| 1842–1862 | *Государственная внешняя торговля в разных ее видах за … год* |
| 1863–1864 | *Виды государственной внешней торговли за … год* |
| 1865–1866 | *Виды российской внешней торговли за … год* |
| 1867–1869 | *Виды внешней торговли России за … год* |
| 1870–1872 | *Обзор внешней торговли России за … год* |
| 1873–1915 | *Обзор внешней торговли России по Европейской и Азиатской границам за … год* |

| Access | Notes |
|---|---|
| **Presidential Library (Президентская библиотека), St Petersburg**: collections "Государственная внешняя торговля в разных её видах" ◐ [prlib.ru/section/2042263](http://www.prlib.ru/section/2042263) and "Обзор внешней торговли России по европейской и азиатской границам" ◐ [prlib.ru/section/2042262](http://www.prlib.ru/section/2042262) | Most likely the fullest scanned run. The site blocks automated reading, so **I couldn't list the volumes by year**; open the two collection pages in a browser. Confirmed example: the 1875 volume ✔ [prlib.ru/en/item/1499113](http://www.prlib.ru/en/item/1499113) (605 pp., copy from the Russian Geographical Society). An item titled "… за 1861 год" ◐ [prlib.ru/item/1624833](https://www.prlib.ru/item/1624833) also appears. Some prlib items can be read only in the library's remote-access centres; check each. |
| **National Electronic Library (НЭБ)**: e.g. the 1814 volume ◐ [rusneb.ru/catalog/000200_000018_v19_rc_2113667](https://rusneb.ru/catalog/000200_000018_v19_rc_2113667/) | Another scanned source. I couldn't open it. |
| **Print runs in US libraries** (e.g. Penn holds an 1884 customs volume ✔ [catalog record](https://find.library.upenn.edu/catalog/997897263503681)) | Check UC Berkeley and HathiTrust for scanned copies (search the catalog for "Obzor vnieshnei torgovli Rossii" and the corporate author "Russia. Departament tamozhennykh sborov"). I found no HathiTrust record today, which doesn't mean there isn't one. |

**Strengths:** official, annual, one agency for 1864–1915, quantities from 1806 and country tables from 1827. Values recorded to the ruble.

**Limitations** (from Valetov 2017 ✔ [PDF](https://www.hist.msu.ru/Dynamics/data/Valetov_ENOJ2017.pdf), unless marked):
- 1865–1871 values are unreliable; 1882–1893 values by country per commodity weren't published.
- Commodity categories aren't comparable over time. The aggregate groups used by historians ("Металлические изделия", "Химические материалы") don't name arms, so **arms will be in the detailed commodity lists, not the summary tables**.
- Smuggling, especially on the Chinese border in the Amur and Primorye regions in the 1880s–90s.
- Treasury (казённые) imports: not yet checked. Read each volume's introduction for how goods for the War and Navy Ministries were recorded (unverified).

**Search terms for the arms lines** (pre-reform spelling in brackets): оружие [оружіе], огнестрельное оружие, ружья, винтовки, револьверы, пистолеты, патроны, гильзы, капсюли/пистоны, порох, динамит, взрывчатые вещества, орудия/пушки, снаряды, военные снаряды/припасы, холодное оружие, сабли, штыки; raw materials: селитра, сера. Values in rubles (credit or gold rubles: check each volume, as the basis changed with the 1897 currency reform); quantities usually in пуды (1 пуд = 16.38 kg) or штуки (pieces).

---

## 2. Machine-readable data from the yearbooks (MSU, 1802–1917)

| Source | Access | Coverage | Strengths and limitations |
|---|---|---|---|
| **"Russian Empire Foreign Trade Statistics, 1802–1917"**, T. Ya. Valetov, Moscow State University ✔ [foreign_trade_en.htm](https://www.hist.msu.ru/Dynamics/foreign_trade_en.htm) | Free .xls downloads | Principal goods 1802–1917; totals by country 1827–1917; **every commodity for each year 1896–1917** (e.g. `https://www.hist.msu.ru/Dynamics/trade/1913.xls`, one file per year) | Transcribed from the yearbooks, so a quick way to find which arms lines exist and their values for 1896–1914. **I couldn't download the files from here** (the host blocked my connection), so I haven't seen whether arms rows are in them. For 1815–1895 it has only principal goods, which don't include arms. Use it as a finding aid, then take figures from the scans, as you did for Japan. |
| Pokrovsky, V. I., *Сборник сведений по истории и статистике внешней торговли России*, vol. 1 (St Petersburg, 1902), published by the Department of Customs Duties | Print; check Presidential Library / HathiTrust | 1802–1900, 71 export and 119 import series | An official retrospective compilation. Useful to confirm category changes. Probably no arms series. |

---

## 3. Monthly and quarterly customs bulletins (1884–1919)

| Source | Access | Coverage | Strengths and limitations |
|---|---|---|---|
| ***Сведения о внешней торговле по европейской границе*** (*Commerce extérieur de la Russie par la frontière d'Europe*), Department of Customs Duties statistical series | Presidential Library ✔ [series record](https://prlib.ru/en/item/1625558); example issues for 1887 ✔ [1625580](https://prlib.ru/en/item/1625580), [1624786](https://prlib.ru/en/item/1624786) | 1884–1917, cumulative periods (e.g. Jan–Apr, Jan–Oct) | **European border only.** Cumulative, so take the year-end issue or subtract. Useful for timing and as a check for the 1882–1893 gap, but coverage of arms lines not yet checked. Penn has the 1884 volume *Свѣдѣнія о внѣшней торговлѣ по европейской границѣ и отчетъ о таможенныхъ сборахъ за 1884 г.* ✔ |

---

## 4. War and Navy Ministry records (state purchases and transfers)

These cover the part the customs tables probably miss. None of the items below has been opened at page level.

| Source | Holder / access | Coverage | Strengths and limitations |
|---|---|---|---|
| **Всеподданнейший отчет о действиях Военного министерства за … год** (War Ministry's annual report to the Tsar), with a section for the Main Artillery Directorate (ГАУ) | Several volumes on НЭБ ◐ (e.g. [003839808](https://rusneb.ru/catalog/000199_000009_003839808/), [003839809](https://rusneb.ru/catalog/000199_000009_003839809/), [003839810](https://rusneb.ru/catalog/000199_000009_003839810/), [003839798](https://rusneb.ru/catalog/000199_000009_003839798/); I couldn't confirm their years) | Roughly 1858–1914 (unverified) | Reports orders placed abroad, rifles and guns received, and arsenal output. Narrative with some tables. Likely the best annual Russian source for state imports. |
| ***Столетие Военного министерства 1802–1902***, esp. **vol. 6, pt. 1, "Главное артиллерийское управление"** | Presidential Library catalog ✔ ([artillery catalog page](https://prlib.ru/en/catalog/53414); series volume example ✔ [T. 4](https://www.prlib.ru/en/node/454076)) | 1802–1902 | Official centenary history. Gives the procurement story (foreign orders, contract quantities) for the 19th century. Not a yearly series. |
| *Исторический очерк деятельности военного управления в России в первое двадцатипятилетие … царствования … Александра II (1855–1880)*, 6 vols (1879–81) | Print; check НЭБ / HathiTrust | 1855–1880 | Covers the rearmament with foreign rifles (Berdan rifles made by Colt, Smith & Wesson revolvers). |
| **Всеподданнейший отчет по Морскому министерству** and *Морской сборник* (Navy Ministry journal, monthly from 1848) | Print; *Морской сборник* widely scanned | 1848–1914 | Warships and naval guns ordered abroad. Decide first whether warships count as "arms" (see scope questions). |
| Council of Ministers case files on War Ministry bills (e.g. 1911 bill on replenishing artillery stock) | Presidential Library ✔ [catalog page](https://www.prlib.ru/en/catalog/53023?page=179) (RGIA copies) | 1900s–1914 | Budget and contract decisions. Occasional, not systematic. |
| **Archives**: RGVIA, Moscow (Main Artillery Directorate, fond 504, unverified); RGAVMF, St Petersburg (Navy); AVPRI (Foreign Ministry, for arms sent to the Balkans, Persia and Abyssinia); RGIA (Ministry of Finance, Department of Customs Duties) | On-site; access for foreign researchers is difficult at present | Whole period | Contracts, delivery lists, export permits. The only source for many government-to-government transfers. Expensive in time. |

**Known purchases to look for, as checks on coverage** (from general histories, not yet checked in Russian records): about 30,000 Berdan I rifles from Colt (around 1868–70); Smith & Wesson Model 3 revolvers (1870s); Krupp artillery (1860s–70s); Mosin rifles from the French state arsenal at Châtellerault (ordered 1891, made 1892–95); warships from Cramp (US), French and German yards (1898–1904); purchases during the Russo-Japanese War (1904–05). If a year with a large known order shows nothing in the customs tables, that tells you how the tables treated state imports.

---

## 5. Law and tariff records (what was allowed, and how it was classified)

| Source | Access | Use |
|---|---|---|
| ***Полное собрание законов Российской империи*** (Complete Collection of Laws), 1st series (to 1825), 2nd (1825–81), 3rd (1881–1913) | National Library of Russia digital collection (check nlr.ru) and other scans | The tariff laws of 1816, 1819, 1822, 1850, 1857, 1868, 1891 and 1903, and decrees on bans or state monopolies on arms, gunpowder and saltpetre. Tells you which years private arms imports were banned or required permits. |
| Tariff texts, e.g. *Tarif général des douanes de l'Empire de Russie et du Royaume de Pologne* (1868) | HathiTrust (Department of Trade and Manufactures publications ✔ [list](https://onlinebooks.library.upenn.edu/webbin/who/Russia%2e%20Departament%20torgovli%20i%20manufaktur)) | Lists the arms tariff lines, which are the categories the yearbook used for the same period. Read alongside each period's yearbook. |

---

## 6. Parts of the Empire with separate records

| Territory | Source | Access | Notes |
|---|---|---|---|
| **Finland** (Grand Duchy, own customs until 1917) | Finnish customs statistics, e.g. *Finlands handel och sjöfart på Ryssland och utrikes orter samt uppbörden vid tullverket år …* (Suomen virallinen tilasto, series I) | Statistics Finland's open archive, free PDFs ✔ e.g. [1891](https://otos.stat.fi/items/1b3b988b-9967-4f46-8799-c5b0cb937cf3/full); also [1881–82](https://otos.stat.fi/items/911aa207-9b82-4b56-8dd2-31bca0735aee/full), [1885–86](https://otos.stat.fi/items/6a74b0e1-383d-47d1-ae8d-b000528b3eac/full), [1906](https://otos.stat.fi/items/ea3f02b4-503f-4912-a6cd-c38639f29c0e/full) ◐ | Created by the Grand Duchy's customs board, not the Russian Ministry of Finance. In Swedish (some years Finnish). Russian yearbooks also had separate Finland tables in 1824–1882. I couldn't open a PDF to check the arms lines. |
| **Kingdom of Poland** (to 1850) | Separate tables in the Russian yearbooks, 1823–1850 | As section 1 | Included in Russian figures from 1851. |
| **Asian border** (Kyakhta, Central Asia, Persia, Caucasus, Far East) | Asian-border volumes/tables of the yearbook; Kyakhta trade 1792–1850 on the MSU site ✔ | As sections 1–2 | Arms exports to Persia and Central Asia are most likely here. Smuggling and changing customs lines make the series unstable. Russian consular reports from China and Mongolia 1912–16 (*Донесения русских консульских представителей за границей по торгово-промышленным вопросам*, Ministry of Commerce and Industry) ✔ [example](https://prlib.ru/en/item/800073) are remote-access only. |

---

## 7. Optional cross-checks created outside Russia

Leave these out if you keep the China rule (home-country records only). They're the standard way to estimate what the Russian tables missed.

| Source | Access | Use |
|---|---|---|
| UK *Annual Statement of the Trade of the United Kingdom* (exports of arms, ammunition and gunpowder by country) | House of Commons Parliamentary Papers (ProQuest, via Berkeley); HathiTrust | Britain's arms exports to Russia, yearly, from the 1850s. |
| Germany, *Statistik des Deutschen Reichs* (foreign trade volumes, from 1880) | HathiTrust; German digital libraries | Krupp and Mauser-era exports. Also a mirror check for the Germany dataset. |
| France, *Tableau général du commerce de la France* | Gallica (BnF) | French arms exports, including the 1890s rifle orders, if they were recorded. |
| US, *Foreign Commerce and Navigation of the United States* | HathiTrust | 1868–78 rifle and revolver orders. |
| British *Diplomatic and Consular Reports* on Russia | Parliamentary Papers | Narrative; sometimes mentions arms orders and smuggling. |
| Japan and China datasets already in this project | Project workbooks | Mirror check: Japanese and Chinese imports from Russia, especially Manchuria after 1898. |

---

## Gaps and uncertainties

- **Volume links by year are not yet listed.** I couldn't read the Presidential Library collection pages (automated reading is blocked), so the next step is to open the two collection pages in a browser and make a year-by-link list like [china-customs-scans-1859-1914.md](china-customs-scans-1859-1914.md).
- **No volume has been opened.** I haven't confirmed that arms appear as separate lines in any year, or how state purchases were recorded.
- **1882–1893** lacks values by country per commodity, and **1865–1871** values are unreliable.
- **1815–1826** has no country breakdown, and arms may be missing because of bans.
- War years (1853–56, 1877–78, 1904–05, 1914) are likely to under-record military imports.
- Statements marked "unverified" (report years, archive fond numbers, treasury-import rules) need checking.

## Suggested order of work

1. Download the MSU 1913 file and search it for the arms terms in section 1. Then find the same lines in the 1913 *Обзор* scan and check the volume's notes on treasury imports.
2. Repeat for one year in each period (e.g. 1900, 1885, 1875, 1850, 1830) to see how the arms lines and country tables change.
3. For one year with a known large order (e.g. 1894, Châtellerault rifles), compare the customs figures with the War Ministry annual report to see how much the trade tables miss.
4. Then decide the workbook layout, probably recorded trade and state purchases in separate columns as for China.

## Scope questions

1. **Finland**: include its separate customs statistics as part of Russia, list it separately, or leave it out?
2. **Warships and naval guns**: do they count as arms (they were Russia's largest foreign purchases around 1900)?
3. **Partner-country cross-checks (section 7)**: keep them out, as for China, or allow them for the 1882–1893 gap and state purchases?
4. **Exports**: Russia's arms exports were mostly government gifts or loans to other states. Should transfers that weren't trade count?
