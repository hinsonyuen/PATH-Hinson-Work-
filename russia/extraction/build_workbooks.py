"""Rebuild Russia_Arms_Imports / Russia_Arms_Exports workbooks from staging/<YEAR>.json.

Safe to run any number of times: the workbooks are regenerated in full from the staging
files and the work list, so a run never depends on the previous workbook state.
Usage: python3 build_workbooks.py
"""
import json, glob, os, tempfile, shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment

ROOT = "/mnt/project-files/russia"
HERE = os.path.join(ROOT, "extraction")
STAGING = os.path.join(HERE, "staging")
OUTDIR = os.path.join(ROOT, "workbooks")
OUT = {
    "imports": os.path.join(OUTDIR, "Russia_Arms_Imports_1822-1914.xlsx"),
    "exports": os.path.join(OUTDIR, "Russia_Arms_Exports_1822-1914.xlsx"),
}
YEARS = list(range(1914, 1821, -1))  # newest first, like the Japan and China workbooks
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
HEAD_FONT = Font(bold=True, color="FFFFFF")
GREY = Font(italic=True, color="808080")
CAT_ORDER = ["Raw material", "Small arms", "Large guns", "Ammunition", "Explosives", "Edged weapons", "Parts", "Other military"]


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
    cols = ["Type", "Type (as printed)", "Category", "Raw material", partner, "Frontier",
            "Quantity", "Unit", "Value (rubles)", "Ruble", "Entry"]
    widths = [40, 44, 15, 11, 22, 12, 13, 10, 15, 10, 10]
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    notes = []
    for y in YEARS:
        ws = wb.create_sheet(str(y))
        header(ws, cols, widths)
        u, d = work.get(y), staged.get(y)
        if not u:
            ws.append(["No data: no trade volume for this year is in the source set"] + [""] * 10)
            ws.cell(row=2, column=1).font = GREY
            notes.append((str(y), "Missing year: no annual volume or bulletin for this year is in the source set. Missing data is not zero trade."))
            continue
        if not d:
            ws.append(["Pending: not yet processed"] + [""] * 10)
            ws.cell(row=2, column=1).font = GREY
            continue
        rows = sorted(d.get(kind, []), key=lambda r: (
            CAT_ORDER.index(r.get("category")) if r.get("category") in CAT_ORDER else 99,
            str(r.get("type") or ""), str(r.get("frontier") or ""), str(r.get("partner") or "")))
        for r in rows:
            q, v = r.get("quantity"), r.get("value_rubles")
            ws.append([r.get("type"), r.get("type_original") or "", r.get("category") or "",
                       "Yes" if r.get("raw_material") else "No", r.get("partner") or "Not specified",
                       r.get("frontier") or "", q if q not in (None, "") else "N/A", r.get("unit") or "",
                       v if v not in (None, "") else "N/A", r.get("ruble") or "", r.get("entry") or "Trade"])
            row = ws.max_row
            for c in (7, 9):
                if isinstance(ws.cell(row=row, column=c).value, (int, float)):
                    ws.cell(row=row, column=c).number_format = "#,##0.##"
            art = f"Tariff article {r['tariff_article']}; " if r.get("tariff_article") else ""
            text = f"{art}Source: {r.get('source') or ''}" + (f"\n{r['note']}" if r.get("note") else "")
            ws.cell(row=row, column=1).comment = Comment(text, "Claude")
        if not rows:
            ws.append(["No arms entries found in this year's source"] + [""] * 10)
            ws.cell(row=ws.max_row, column=1).font = GREY
        if d.get("partial"):
            ws.append(["Partial: this year is still being processed"] + [""] * 10)
            ws.cell(row=ws.max_row, column=1).font = GREY

    ns = wb.create_sheet("Notes")
    header(ns, ["Year", "Note"], [10, 140])
    general = [
        ("All", "Sources: Gosudarstvennaia vneshniaia torgovlia v raznykh eia vidakh (1822-1860) and Obzor vneshnei torgovli Rossii po evropeiskoi i aziatskoi granitsam (1866-1914), scanned from HathiTrust; Svedeniia o vneshnei torgovle (monthly bulletin) for years with no annual volume. The cell comment on each Type shows file, page and table."),
        ("All", "Values are in rubles as printed, never converted. The Ruble column says which ruble the volume uses: assignat (paper, before c.1839), silver, credit, or gold (credit = gold from 1897). N/A = not printed."),
        ("All", "Quantity is in the unit printed (pud = 16.38 kg, funt = 0.41 kg, pieces). Never converted."),
        ("All", "Imported from / Exported to = the country as printed; 'Not specified' where the volume gives only a national or frontier total. Frontier = European / Asian / Finland etc. where the table separates them."),
        ("All", "Category: Raw material (sulphur, saltpetre, other explosive ingredients), Small arms, Large guns, Ammunition (cartridges, caps, shells, bullets and shot), Explosives (gunpowder, dynamite, pyroxylin), Edged weapons, Parts, Other military."),
        ("All", "1896-1914 national totals were checked against the Moscow State University tables (hist.msu.ru, Dynamics project, yearly_trade_<year>.xls). The result for each year is below."),
        ("All", "Years marked part 1 or part 2 only: the other part of that year's Obzor (European or Asian frontier trade) is not in the source set, so the sheet covers only part of Russia's trade."),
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
