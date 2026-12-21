# Russia arms trade extraction: rules for each scheduled run

Goal: two workbooks, `Russia_Arms_Imports_1822-1914.xlsx` and `Russia_Arms_Exports_1822-1914.xlsx`
(one sheet per year), in the same spirit as the Japan and China workbooks of the PATH project.
Everything lives in `/mnt/project-files/russia/`. `/mnt/project-files` is a network mount: use a trailing slash
on folder paths, never search the whole mount, and re-read a shared file about 10 s after writing it.

Sources (`russia/raw/`, scanned PDFs from HathiTrust with a rough OCR text layer):
- *Gosudarstvennaia vneshniaia torgovlia v raznykh eia vidakh* (1822–1860) and
  *Obzor vneshnei torgovli Rossii po evropeiskoi i aziatskoi granitsam* (1866–1914), annual.
- *Svedeniia o vneshnei torgovle* (monthly bulletin, 1884–1916), used only where the work list says so.
- `russia/raw/MSU_ForeignTrade/yearly_trade_<YEAR>.xls` (1896–1917): national totals per tariff article
  (no country split), typed in by Moscow State University. Use them ONLY as a cross-check.
Pre-1918 spelling throughout (ѣ, і, ъ). Values in rubles; quantities mostly in pud (пуд) or pieces (штук).

## What one run does
1. Read `russia/extraction/worklist.json`. Take the **first** unit for your task letter (A, B, C or D)
   that has neither `staging/<YEAR>.json` nor a `staging/<YEAR>.lock` younger than 3 hours.
   Create `staging/<YEAR>.lock` (write the time and your task letter) before you start.
   If no unit is left, your range is finished (see the end).
2. Find the arms pages: `python3 /mnt/project-files/russia/extraction/find_hits.py <pdf> [first last]`
   prints every page whose OCR text mentions an arms keyword (old and new spelling). The OCR scrambles table
   columns, so use it only to FIND pages. For multi-year volumes, first locate this year's section (the
   table of contents near the front, or the year in running headers) and pass that page range.
3. Read the figures from the page image, never from the OCR text:
   `pdftoppm -f <p> -l <p> -r 130 -png <pdf> /tmp/ru_<YEAR>_p<p>` then open the PNG with the Read tool.
   Crop or render at a higher resolution (`-r 200`, or `-x/-y/-W/-H`) when digits are small. Keep images in /tmp.
4. Find the right table. In order of preference:
   a. a table giving each article **by country** (по государствам / по странамъ / по мѣстамъ происхожденія /
      назначенія), whole Empire, for the year;
   b. if the volume has no country table for an article, the table **by frontier / customs district**
      (по границамъ, по таможнямъ) giving the national total; record the national total with
      partner "Not specified" and the frontier in `frontier`;
   c. the narrative introduction (e.g. "61% of arms imports came from Germany") is NOT data: use it only in `note`.
   Volumes usually print the same article in several places (by frontier, by customs house, by country,
   summary). Enter each article ONCE per partner: do not add frontier rows and country rows together.
   If a table prints both "European frontier" and "Asian frontier" country sections, keep them as separate rows
   with `frontier` = "European" / "Asian" / "Finland" / "Black Sea" etc. as printed.
5. Write `staging/<YEAR>.json` (format below), delete the lock, then run
   `python3 /mnt/project-files/russia/extraction/build_workbooks.py` (it rebuilds BOTH workbooks from all staging
   files; never edit the .xlsx by hand).
6. Append one line to `progress.log`: UTC time, task letter, year, rows imports/exports, check result, doubts.
7. Push to GitHub: `bash /mnt/project-files/russia/extraction/sync_repo.sh "Russia: <YEAR>, <n> import rows, <m> export rows"`.
   If it prints PUSH FAILED, note it in progress.log and carry on (the next run retries).

A run has roughly 45 minutes. If a year is too big to finish, save what you have with `"partial": true` and a
`resume` note saying which pages/articles are left, keep the lock, and finish it on your next run
(a partial file with your task letter is yours to resume even though the staging file exists).

## What to record
Imports, exports, and re-exports (вывозъ иностранныхъ товаровъ) of:
- **Raw material** (`raw_material: true`, category "Raw material"): sulphur (сѣра, incl. brimstone, sulphur ore),
  saltpetre (селитра: potassium, Chile/sodium nitrate), other explicit explosive ingredients (chlorate of potash,
  nitric acid only if the table groups it with explosives). NOT lead, iron, copper or general metals.
- **Small arms**: firearms for hand use (оружіе огнестрѣльное ручное), rifles, muskets, guns for hunting,
  revolvers, pistols.
- **Large guns**: cannon, ordnance, artillery pieces (орудія, пушки), gun carriages (лафеты).
- **Ammunition**: cartridges (патроны), cartridge cases (гильзы for arms, NOT папиросныя = cigarette tubes),
  percussion caps (пистоны, капсюли for arms; NOT bottle caps), shells and projectiles (снаряды, бомбы,
  гранаты), lead bullets and shot (пули и дробь).
- **Explosives**: gunpowder (порохъ), smokeless powder, pyroxylin, dynamite, melinite and other explosives
  (взрывчатыя вещества), fuses, detonators.
- **Edged weapons**: sabres, swords, bayonets, blades (оружіе бѣлое, клинки, сабли, шашки, штыки, кортики).
- **Parts**: parts and accessories of firearms (принадлежности къ огнестрѣльному оружію).
- **Other military**: torpedoes, mines, military stores, only when listed as such. NOT ships, NOT "machines and
  implements" (орудія = implements in agriculture/industry), NOT чугунъ/мѣдь "въ штыкахъ" (pig iron/copper ingots).

Columns per row (staging JSON keys):
- `type`: English name, e.g. "Firearms, hand (rifles, revolvers etc.)"; `type_original`: the Russian wording as
  printed (keep old spelling); `tariff_article`: e.g. "159 б" if printed.
- `category`: one of Raw material / Small arms / Large guns / Ammunition / Explosives / Edged weapons / Parts / Other military.
- `raw_material`: true/false.
- `partner`: the country as printed, in English (Германія -> "Germany", Великобританія -> "Great Britain",
  Австро-Венгрія -> "Austria-Hungary", С.-А. Соед. Штаты -> "United States", Турція -> "Ottoman Empire",
  Персія -> "Persia", Китай -> "China"). null if the table gives no country. "Other countries" (прочія страны)
  is a row of its own. Colonies stay as printed (e.g. "British India").
- `frontier`: European / Asian / Finland / Black Sea / Baltic etc., as the table states; null if whole Empire.
- `quantity`, `unit`: as printed (pud, funt, pieces, thousand pieces). null if not printed. Never convert.
- `value_rubles`: as printed; null if not printed. `ruble`: the currency the volume states
  ("assignat", "silver", "credit", "gold"); before 1839 values are usually in assignat (банковые ассигнаціи) rubles,
  1839–1896 in silver or credit rubles as the volume says, from 1897 credit = gold. Never convert.
- `entry`: "Trade" (default), "Re-export", or "Transit" if a transit table lists arms.
- `source`: file name, PDF page number, and table name/number, e.g. "1903_Obzor...pdf p.606, Табл. X, Привозъ по государствамъ".
- `note`: doubtful digits ("3 or 8"), merged lines, anything a historian should know.
- "—" or blank in the table = null, not 0. Write 0 only if the table prints 0.

## Checks before saving
- The partner rows of an article should add up to the article's printed total (Итого / Всего). Record the
  printed total for each article in `totals` and say in `check` whether the rows match.
- 1896–1914: compare your national totals with `MSU_ForeignTrade/yearly_trade_<YEAR>.xls`
  (sheet Привоз = imports, Вывоз = exports; columns Ценность (руб), Количество (пуд)). Note the result in `check`.
  A mismatch is not a reason to change a figure: re-read the page, then keep what the page says and note it.

## staging/<YEAR>.json format
```json
{
  "year": 1903, "task": "D", "files": ["1903_Obzor_uc1.c2630433.pdf"],
  "processed_at": "2026-12-21 05:10 UTC", "partial": false, "resume": "",
  "imports": [
    {"type": "Firearms, hand", "type_original": "Оружіе огнестрѣльное, ручное", "tariff_article": "159 б",
     "category": "Small arms", "raw_material": false, "partner": "Germany", "frontier": null,
     "quantity": 5210, "unit": "pud", "value_rubles": 797000, "ruble": "credit", "entry": "Trade",
     "source": "1903_Obzor_uc1.c2630433.pdf p.606, Привозъ по государствамъ", "note": ""}
  ],
  "exports": [],
  "totals": [{"list": "imports", "type": "Firearms, hand", "quantity": 8544, "value_rubles": 1305544, "source": "p.351 Табл. VII"}],
  "check": "Partner rows match printed totals for all articles. MSU 1903 Привоз 159б: 1,305,544 rub, 8,544 pud: match.",
  "year_notes": ["Anything a reader of the workbook should know about this year, or 'No arms entries found.'"]
}
```
If a year has no arms entries at all, still write the file with empty lists and a year note, so it is not repeated.

## When the range is done
Post one short message in the thread (if you can) with the row totals for your range, then delete your own
scheduled task (list_triggers, find "Russia arms data entry <letter>", delete_trigger).
