# Austria-Hungary arms trade extraction: rules for each scheduled run

Goal: two workbooks, `Austria-Hungary_Arms_Imports_1831-1913.xlsx` and `Austria-Hungary_Arms_Exports_1831-1913.xlsx`
(one sheet per year), in the same spirit as the Japan, China and Russia workbooks of the PATH project.
Shared state lives in `/mnt/project-files/austria-hungary/` (cloud container). `/mnt/project-files` is a network
mount: use a trailing slash on folder paths, never search the whole mount, re-read a shared file ~10 s after writing it.

## Where the sources are: on Hinson's PC, not in the container
The PDFs (about 20 GB) are in `C:\Users\user\Downloads\AHRawData\` on Hinson's Windows PC. Reach them with the
`mcp__remote-devices__*` tools (load them with ToolSearch if deferred):
- `device_bash` runs Linux commands on the PC. The folders are mounted at `$HOME/mnt/Downloads/AHRawData/` (read-only)
  and `$HOME/mnt/Documents/AHExtraction/` (writable work folder). Run `ls $HOME/mnt/` first to confirm.
  Each call may run at most 180 s (pass timeout_ms 175000). Never delete or move anything in Downloads.
- `device_stage_files` copies a file from the PC into the container (it appears under `/mnt/user-data/uploads/...`;
  the result gives the exact `stagedPath`), so you can open a page image with the Read tool.
- If the remote-devices tools are missing or the PC is offline: append "PC offline, nothing done" to progress.log and stop.
  Do not create a lock in that case.

Tools already on the PC (in `$HOME/mnt/Documents/AHExtraction/`):
- `find_hits.py <pdf> [first last] [--ocr]`: lists pages whose text mentions an arms keyword. HathiTrust/Google
  volumes (1879-1913) have a text layer: scan about 600 pages per call. ÖNB volumes (1831-1877, `*_ONB.pdf`) have NO
  text layer: add `--ocr` and keep each call to about 15 pages (5-6 s per page; results are cached in `ocr/`).
- `render_page.sh <YEAR> <pdf> <page> [dpi] [pdftoppm crop args]`: renders a page to
  `AHExtraction/pages/<YEAR>/`, and prints its Windows path. Stage that path with `device_stage_files` and Read the PNG.
  Use dpi 90-110 to look at a whole page, 150-200 with a crop (`-x -y -W -H`, pixels at that dpi) to read digits.

## What one run does
1. Read `extraction/worklist.json`. Take the **first** unit for your task letter (A, B, C or D) that has neither
   `staging/<YEAR>.json` nor a `staging/<YEAR>.lock` younger than 3 hours. Create `staging/<YEAR>.lock`
   (time and task letter) before you start. A `staging/<YEAR>.json` with `"partial": true` and your task letter is yours
   to resume first. If no unit is left, your range is finished (see the end).
2. Find the arms tables.
   - ÖNB volumes 1831-1877 (Ausweise über den Handel von Oesterreich): no text layer. Render the contents pages
     (Inhalt / Übersicht, usually within the first 15 pages) at 90 dpi and read them to see which tables exist and in what
     order. The commodity tables follow the tariff classes; arms, gunpowder, saltpetre and sulphur sit in the classes for
     metal goods (Metallwaaren / Eisenwaaren: Gewehre, Waffen), chemical products (Schießpulver, Salpeter, Schwefel)
     and "Kurze Waaren". Then jump through the volume rendering single pages at 90 dpi, using the running heads,
     to land on the right class, and use `find_hits.py --ocr` on small ranges to confirm.
   - 1879-1913 volumes: run `find_hits.py` over the whole file in ranges of ~600 pages, then look at the hit pages.
     From 1891 the series has several volumes per year (by goods and country of origin/destination; by customs offices;
     summaries). Prefer the volume/table that gives each article **by country**.
3. Read every figure from the page image, never from OCR text. Crop and zoom when digits are small.
4. Choose the table. In order of preference:
   a. each article **by country** of origin (Einfuhr, Herkunftsland) or destination (Ausfuhr, Bestimmungsland),
      for the whole customs area, for the year;
   b. if there is no country split, the article's total for the customs area (partner "Not specified"), or by
      frontier/customs district if that is all there is (put the frontier as partner, e.g. "Saxon frontier", and say so in note);
   c. narrative text is NOT data: use it only in `note`.
   Enter each article ONCE per partner per trade regime. Do not add district rows and country rows together.
5. Write `staging/<YEAR>.json` (format below), delete the lock, then run
   `python3 /mnt/project-files/austria-hungary/extraction/build_workbooks.py` (rebuilds BOTH workbooks from all staging
   files; never edit the .xlsx by hand).
6. Append one line to `extraction/progress.log`: UTC time, task letter, year, rows imports/exports, check result, doubts.
7. Push: `bash /mnt/project-files/austria-hungary/extraction/sync_repo.sh "Austria-Hungary: <YEAR>, <n> import rows, <m> export rows"`.
   If it prints PUSH FAILED, note it in progress.log and carry on (the next run retries).

A run has roughly 45 minutes. If a year is too big to finish, save what you have with `"partial": true` and a
`resume` note saying which pages/articles are left, keep the lock, and finish it on your next run.

## What to record
Imports and exports (and re-exports/transit if a table lists arms there) of:
- **Raw material** (`raw_material: true`, category "Raw material"): sulphur (Schwefel, raw and refined; NOT
  Schwefelsäure, Schwefelkies, Schwefeläther), saltpetre (Salpeter: Kalisalpeter, Natronsalpeter / Chilisalpeter),
  other explicit explosive ingredients (chlorsaures Kali) only if listed with explosives.
- **Small arms**: Gewehre, Flinten, Büchsen, Pistolen, Revolver, Feuerwaffen, Handfeuerwaffen; Jagdgewehre.
- **Large guns**: Kanonen, Geschütze, Lafetten.
- **Ammunition**: Patronen, Patronenhülsen, Zündhütchen (percussion caps; NOT Zündhölzchen = matches), Geschosse,
  Projektile, Granaten, Kugeln and Schrot (lead shot).
- **Explosives**: Schießpulver, rauchloses Pulver, Dynamit, Sprengstoffe, Zündschnüre (fuses), Sprengkapseln.
- **Edged weapons**: Säbel, Degen, Bajonette, Klingen (weapon blades; NOT Sensen/Sicheln/Futterklingen = scythes).
- **Parts**: Waffenbestandtheile, Gewehrläufe, Gewehrschlösser.
- **Other military**: Torpedos, Minen, Kriegsmaterial, only when listed as such. NOT ships, NOT matches (Zündwaren
  in the sense of Zündhölzchen), NOT Pulver meaning powdered goods (Kaffeepulver, Farbpulver).

Staging JSON keys per row:
- `type`: English name, e.g. "Firearms (Gewehre)"; `type_original`: the German wording as printed (keep old spelling);
  `tariff_number`: tariff number/class if printed.
- `category`: Raw material / Small arms / Large guns / Ammunition / Explosives / Edged weapons / Parts / Other military.
- `raw_material`: true/false.
- `partner`: country as printed, in English (Deutschland/Deutsches Reich/Zollverein -> "Germany" or "Zollverein" as
  printed, Preußen -> "Prussia", Bayern -> "Bavaria", Sachsen -> "Saxony", Großbritannien/England -> "Great Britain",
  Russland -> "Russia", Türkei -> "Ottoman Empire", Italien -> "Italy", Schweiz -> "Switzerland", Frankreich -> "France",
  Rumänien -> "Romania", Serbien -> "Serbia", Vereinigte Staaten -> "United States"). Keep historical states as printed
  (Sardinien, Kirchenstaat, Modena, Moldau und Walachei). "Other countries" (andere Länder) is a row of its own. null if none.
- `region`: customs region if the table separates them (e.g. "Hungary and Transylvania" for intermediate trade before 1851,
  "Dalmatia", "Lombardy-Venetia"); null for the whole customs area.
- `quantity`, `unit`: as printed (Wiener Centner, Zollcentner, metrische Centner / q, Stück, Pfund). null if not printed. Never convert.
- `value`: as printed (a number); null if not printed.
- `currency`: exactly one of "fl CM" (Gulden Conventionsmünze, to 1858), "fl ÖW" (Gulden österreichischer Währung,
  1858-1899), "K" (Kronen, from 1892, only unit from 1900); if the volume uses something else write it as printed
  (it will be shown but not converted). If values are printed in thousands, multiply by 1000 in `value` and say so in `note`.
  The builder converts every value into BOTH Gulden ö.W. and Kronen (100 fl CM = 105 fl ÖW; 1 fl ÖW = 2 K).
- `entry`: "Special trade" (default: freier Verkehr / Spezialhandel), "Re-export", "Transit" or "Improvement trade" (Vormerkverkehr).
- `source`: file name, PDF page number, and table name/number, e.g. "AH_1913_v1-2_..._full.pdf p.341, Tab. Einfuhr nach Herkunftsländern".
- `note`: doubtful digits ("3 or 8"), merged lines, official vs declared values (amtlicher Wert / Handelswert),
  anything a historian should know. This fills the "Other information" column.
- "—" or blank in the table = null, not 0. Write 0 only if the table prints 0.

## Checks before saving
- The partner rows of an article should add up to the printed total (Summe / Zusammen / Gesamt). Record the printed
  total for each article in `totals` and say in `check` whether the rows match. If not, re-read the page; keep what the
  page says and note the mismatch.
- Where the same article appears in a summary table, compare the national total with it and note the result.

## staging/<YEAR>.json format
```json
{
  "year": 1913, "task": "D", "files": ["AH_1913_v1-2_StatAuswHandel_HT-uc1b2880880_full.pdf"],
  "processed_at": "2026-12-28 19:10 UTC", "partial": false, "resume": "",
  "imports": [
    {"type": "Firearms (Gewehre)", "type_original": "Gewehre", "tariff_number": "516",
     "category": "Small arms", "raw_material": false, "partner": "Germany", "region": null,
     "quantity": 123, "unit": "q", "value": 456000, "currency": "K", "entry": "Special trade",
     "source": "AH_1913_v1-2_..._full.pdf p.341, Einfuhr nach Herkunftsländern", "note": ""}
  ],
  "exports": [],
  "totals": [{"list": "imports", "type": "Firearms (Gewehre)", "quantity": 500, "value": 1200000, "source": "p.341"}],
  "check": "Partner rows match printed totals for all articles.",
  "year_notes": ["Anything a reader of the workbook should know about this year, or 'No arms entries found.'"]
}
```
If a year has no arms entries at all, still write the file with empty lists and a year note, so it is not repeated.
Page images you render stay in `AHExtraction/pages/` on the PC; that is fine. Keep container copies in /tmp.

## When the range is done
Post one short message in the thread (if you can) with the row totals for your range, then delete your own
scheduled task (list_triggers, find "Austria-Hungary arms data entry <letter>", delete_trigger).
