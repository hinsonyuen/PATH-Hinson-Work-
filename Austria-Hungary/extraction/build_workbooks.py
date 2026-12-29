"""Rebuild Austria-Hungary_Arms_Imports / _Exports workbooks from staging/<YEAR>.json.

Safe to run any number of times: the workbooks are regenerated in full from the staging
files and the work list, so a run never depends on the previous workbook state.
Usage: python3 build_workbooks.py
"""
import json, glob, os, tempfile, shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment

ROOT = "/mnt/project-files/austria-hungary"
HERE = os.path.join(ROOT, "extraction")
STAGING = os.path.join(HERE, "staging")
OUTDIR = os.path.join(ROOT, "workbooks")
OUT = {
    "imports": os.path.join(OUTDIR, "Austria-Hungary_Arms_Imports_1831-1913.xlsx"),
    "exports": os.path.join(OUTDIR, "Austria-Hungary_Arms_Exports_1831-1913.xlsx"),
}
YEARS = list(range(1913, 1830, -1))  # newest first, like the Japan and China workbooks
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
HEAD_FONT = Font(bold=True, color="FFFFFF")
GREY = Font(italic=True, color="808080")
CAT_ORDER = ["Raw material", "Small arms", "Large guns", "Ammunition", "Explosives", "Edged weapons", "Parts", "Other military"]


# Conversion to both currencies (see Notes sheet). fl CM = Conventionsmünze gulden (to 1858),
# fl ÖW = österreichische Währung gulden (1858-1899), K = Krone (1892 on; sole unit from 1900).
# 100 fl CM = 105 fl ÖW; 1 fl ÖW = 2 K.
TO_FL = {"fl CM": 1.05, "fl ÖW": 1.0, "K": 0.5}


def both(v, cur):
    if not isinstance(v, (int, float)) or cur not in TO_FL:
        return "N/A", "N/A"
    fl = v * TO_FL[cur]
    return round(fl, 2), round(fl * 2, 2)


def header(ws, cols, widths):
    ws.append(cols)
    for i, c in enumerate(ws[1]):
        c.font, c.fill = HEAD_FONT, HEAD_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = widths[i]
    ws.freeze_panes = "A2"


def load():
    work = {u["year"]: u for u in json.load(open(os.path.join(HERE, "worklist.json")))}
    staged = {}
    for p in glob.glob(os.path.join(STAGING, "*.json")):
        with open(p) as f:
            d = json.load(f)
        staged[int(d["year"])] = d
    return work, staged


def build(kind, work, staged):
    partner = "Imported from" if kind == "imports" else "Exported to"
    cols = ["Type", "Type (as printed)", "Category", "Raw material", partner, "Quantity", "Unit",
            "Value (as printed)", "Currency (as printed)", "Value (Gulden ö.W.)", "Value (Kronen)",
            "Trade regime", "Other information"]
    widths = [40, 44, 15, 11, 24, 13, 12, 16, 12, 16, 16, 16, 60]
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    notes = []
    for y in YEARS:
        ws = wb.create_sheet(str(y))
        header(ws, cols, widths)
        u, d = work.get(y), staged.get(y)
        if not u and not d:
            ws.append(["No data: no trade volume for this year is in the source set"] + [""] * 12)
            ws.cell(row=2, column=1).font = GREY
            notes.append((str(y), "Missing year: no annual volume or bulletin for this year is in the source set. Missing data is not zero trade."))
            continue
        if not d:
            ws.append(["Pending: not yet processed"] + [""] * 12)
            ws.cell(row=2, column=1).font = GREY
            continue
        rows = sorted(d.get(kind, []), key=lambda r: (
            CAT_ORDER.index(r.get("category")) if r.get("category") in CAT_ORDER else 99,
            str(r.get("type") or ""), str(r.get("region") or ""), str(r.get("partner") or "")))
        for r in rows:
            q, v, cur = r.get("quantity"), r.get("value"), r.get("currency")
            fl, kr = both(v, cur)
            other = "; ".join(x for x in [r.get("region") and "Region: " + r["region"], r.get("note")] if x)
            ws.append([r.get("type"), r.get("type_original") or "", r.get("category") or "",
                       "Yes" if r.get("raw_material") else "No", r.get("partner") or "Not specified",
                       q if q not in (None, "") else "N/A", r.get("unit") or "",
                       v if v not in (None, "") else "N/A", cur or "", fl, kr,
                       r.get("entry") or "Special trade", other])
            row = ws.max_row
            for c in (6, 8, 10, 11):
                if isinstance(ws.cell(row=row, column=c).value, (int, float)):
                    ws.cell(row=row, column=c).number_format = "#,##0.##"
            art = f"Tariff article {r['tariff_article']}; " if r.get("tariff_article") else ""
            text = f"{art}Source: {r.get('source') or ''}" + (f"\n{r['note']}" if r.get("note") else "")
            ws.cell(row=row, column=1).comment = Comment(text, "Claude")
        if not rows:
            ws.append([d.get("empty_" + kind) or "No arms entries found in this year's source"] + [""] * 12)
            ws.cell(row=ws.max_row, column=1).font = GREY
        if d.get("partial"):
            ws.append(["Partial: this year is still being processed"] + [""] * 12)
            ws.cell(row=ws.max_row, column=1).font = GREY

    ns = wb.create_sheet("Notes")
    header(ns, ["Year", "Note"], [10, 140])
    general = [
        ("All", "Sources: Ausweise über den Handel von Oesterreich / der österreichisch-ungarischen Monarchie (1831-1880, Austrian National Library and Google Books scans); Österreichische Statistik, Waarenverkehr volumes (1882-1890) and Statistik des auswärtigen Handels des österreichisch-ungarischen Zollgebiets (1891-1913), HathiTrust scans. The cell comment on each Type shows file, page and table."),
        ("All", "Value (as printed) and Currency (as printed) are exactly what the table shows. fl CM = gulden Conventionsmünze (to 1858); fl ÖW = gulden österreichischer Währung (1858-1899); K = Kronen (from 1892, sole unit from 1900)."),
        ("All", "The two converted columns give every value in both local currencies at the legal rates: 100 fl CM = 105 fl ÖW, 1 fl ÖW = 2 K. Values from the Lombardy-Venetia lire or other units are left N/A in the converted columns."),
        ("All", "Quantity is in the unit printed (Zollcentner = 50 kg Zollpfund basis from 1858; Wiener Centner = 56 kg before; metrische Centner/q = 100 kg; Stück = pieces). Never converted."),
        ("All", "Imported from / Exported to = the country or frontier as printed; 'Not specified' where the volume gives only a total. Region holds the customs region when the table separates them (e.g. Austria proper vs Hungary before 1851, or Dalmatia)."),
        ("All", "Trade regime: Special trade (freier Verkehr / Spezialhandel) unless the row says Re-export, Transit, or Improvement trade (Vormerkverkehr)."),
        ("All", "Category: Raw material (sulphur, saltpetre, other explosive ingredients), Small arms, Large guns, Ammunition, Explosives, Edged weapons, Parts, Other military."),
        ("All", "Years with no volume in the source set: 1878, 1881, 1892, 1896, 1904. 1878 is filled in small part from the 1875-1879 comparison tables of the 1879 volume; 1879 has only those tables, and 1880 has imports only. 1892 and 1896 are filled from the 1897 volume, which prints both years by country in rounded values. 1901 and 1903 have only part of their volumes. Missing data is not zero trade."),
    ]
    for r in general:
        ns.append(r)
    for r in notes:
        ns.append(r)
    for y in sorted(staged, reverse=True):
        d = staged[y]
        if work.get(y, {}).get("note"):
            ns.append((str(y), "Source coverage: " + work[y]["note"]))
        for n in d.get("year_notes", []):
            ns.append((str(y), n))
        if d.get("check"):
            ns.append((str(y), "Check: " + d["check"]))
    for row in ns.iter_rows(min_row=2):
        row[1].alignment = Alignment(wrap_text=True, vertical="top")

    cs = wb.create_sheet("Coverage")
    header(cs, ["Year", "Task", "Source files", "Status", "Rows (this workbook)", "Source note"], [8, 6, 60, 28, 12, 70])
    for y in reversed(YEARS):
        u, d = work.get(y), staged.get(y)
        if not u:
            cs.append([y, "", "", "Missing from source set", "", ""])
            continue
        lock = os.path.exists(os.path.join(STAGING, f"{y}.lock"))
        status = ("Partial " if d and d.get("partial") else "Processed ") + d.get("processed_at", "") if d else ("In progress" if lock else "Pending")
        cs.append([y, u["task"], "; ".join(u["files"]), status, len(d.get(kind, [])) if d else "", u.get("note", "")])
    for row in cs.iter_rows(min_row=2):
        row[2].alignment = row[5].alignment = Alignment(wrap_text=True, vertical="top")
    return wb


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    work, staged = load()
    for kind, path in OUT.items():
        wb = build(kind, work, staged)
        fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=OUTDIR)
        os.close(fd)
        wb.save(tmp)
        shutil.move(tmp, path)  # replace in one step so a reader never sees a half-written file
        print("wrote", path)
    print(f"{len(staged)} of {len(work)} years processed")


if __name__ == "__main__":
    main()
