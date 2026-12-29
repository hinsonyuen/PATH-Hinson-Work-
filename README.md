# PATH: arms trade data entry (Hinson)

Data entry for the Path project, a dashboard of the arms trade between countries in the 19th and early 20th centuries.

## japan/ (complete)
- `workbooks/Japan_Arms_Imports_1860-1914.xlsx`, `Japan_Arms_Exports_1860-1914.xlsx`: one sheet per year. Columns: Type, Imported from / Exported to, Count, Value (JPY). Extracted from 大日本外国貿易年表 (Annual Return of the Foreign Trade of the Empire of Japan).
- `workbooks/blanked-cells.md`: cells left blank and why.
- `reports/Japan Data Entry Report.docx`: write-up of the Japan data entry.
- `sources/`: source volumes and page-by-page verification links.
- `japan-arms-trade-prompts.md`: the prompts and workflow used.

## china/ (in progress, updated automatically)
- `workbooks/China_Arms_Imports_1883-1913.xlsx`, `China_Arms_Exports_1883-1913.xlsx`: one sheet per year. Columns: Type, Raw material, Imported from / Exported to, Port, Quarter, Count, Unit, Value (HK Tls), Entry. Extracted from the Chinese Maritime Customs *Customs Gazette* (quarterly, Statistical Series No. 2), Nos. 66-180. The Coverage sheet shows which quarters are processed, pending or missing from the source set.
- `extraction/EXTRACTION_RULES.md`: what is recorded and how.
- `extraction/staging/No###.json`: the extracted rows for each issue; `build_workbooks.py` rebuilds both workbooks from these.
- `extraction/progress.log`: one line per processed issue.
- `sources/`: lists of Chinese customs sources and scans.

The raw OCR text of the Gazette (Gale) and the scanned PDFs are not included.

## russia/
- `workbooks/Russia_Arms_Imports_1822-1914.xlsx`, `Russia_Arms_Exports_1822-1914.xlsx`: one sheet per year. Columns: Type, Type (as printed), Category, Raw material, Imported from / Exported to, Frontier, Quantity, Unit, Value (rubles), Ruble, Entry. Extracted from the Russian foreign-trade statistics (Государственная внешняя торговля, 1822-1860; Обзор внешней торговли России, 1866-1914). 70 years are entered; the Coverage sheet shows the 23 years with no data.
- `extraction/EXTRACTION_RULES.md`: what is recorded and how. `extraction/staging/<YEAR>.json`: extracted rows per year; `build_workbooks.py` rebuilds both workbooks from them. `extraction/progress.log`: one line per processed year.
- `sources/`: list of Russian trade sources.

The scanned PDFs are not included.

## Austria-Hungary/
- `workbooks/Austria-Hungary_Arms_Imports_1831-1913.xlsx`, `Austria-Hungary_Arms_Exports_1831-1913.xlsx`: one sheet per year. Columns: Type, Type (as printed), Category, Raw material, Imported from / Exported to, Quantity, Unit, Value (as printed), Currency (as printed), Value (Gulden ö.W.), Value (Kronen), Trade regime, Other information. Extracted from the Austrian foreign-trade statistics (Ausweise über den Handel, 1831-1880; Österreichische Statistik, 1882-1890; Statistik des auswärtigen Handels, 1891-1913). The Coverage sheet shows which years are processed, pending or missing.
- `extraction/EXTRACTION_RULES.md`: what is recorded and how. `extraction/staging/<YEAR>.json`: extracted rows per year; `build_workbooks.py` rebuilds both workbooks from them. `extraction/progress.log`: one line per processed year.
- `sources/download_manifest.md`: the source volumes (ÖNB, HathiTrust, Google Books) and their file names.

The scanned PDFs (about 20 GB) are not included.
