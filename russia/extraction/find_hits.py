"""List pages of a Russian trade yearbook PDF that mention arms-trade items.
Usage: python3 find_hits.py <pdf> [first_page last_page]
Prints: page number, hit count, the keywords found, and a short context per hit.
The OCR text layer is rough (tables are scrambled), so use it only to FIND pages;
read the figures from the rendered page image (see EXTRACTION_RULES.md)."""
import subprocess, sys, re, collections
pdf = sys.argv[1]
info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 1
b = int(sys.argv[3]) if len(sys.argv) > 3 else pages
# pre- and post-1918 spellings, allowing for OCR damage (і/i, ѣ/е, ъ at word end)
KW = [r"оруж[іiи]", r"огнестр", r"\bружь[яей]", r"\bружей", r"винтов", r"револьв", r"пистолет", r"пушк",
      r"орудi[яй]|орудия|орудій", r"артиллер", r"лафет", r"патрон", r"гильз", r"капсюл", r"пист[оo]н",
      r"снаряд", r"бомб", r"гранат", r"дробь", r"пул[ьи]", r"пор[оo]х", r"пирокс", r"динамит", r"взрывч",
      r"мелинит", r"нитроглиц", r"с[ѣе]р[аыуой]\b|с[ѣе]ра\s", r"селитр", r"сабл", r"шашк", r"штык", r"клинк",
      r"кортик", r"торпед", r"мин[аы]\b", r"военн"]
RX = re.compile("|".join(f"({k})" for k in KW), re.I)
EXCL = re.compile(r"папирос|сельскохоз|земледел|штыках|штыкахъ|штыков|орудия производ|кухон", re.I)
full = subprocess.run(["pdftotext", "-layout", "-f", str(a), "-l", str(b), pdf, "-"], capture_output=True, text=True).stdout
for i, t in enumerate(full.split("\f")):
    p = a + i
    hits = []
    for m in RX.finditer(t):
        ctx = t[max(0, m.start() - 40): m.end() + 50].replace("\n", " ")
        if EXCL.search(ctx):
            continue
        hits.append((m.group(0).lower(), re.sub(r"\s+", " ", ctx)))
    if hits:
        kws = collections.Counter(h[0] for h in hits)
        print(f"p{p}: {len(hits)} hits {dict(kws)}")
        for k, c in hits[:4]:
            print("    ", c[:120])
