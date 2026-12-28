"""Find pages of an Austrian trade-statistics PDF that mention arms-trade goods.
Runs ON HINSON'S PC (device_bash), not in the cloud container:
  python3 $HOME/mnt/Documents/AHExtraction/find_hits.py <pdf> [first last] [--ocr]
HathiTrust/Google volumes have an OCR text layer: pdftotext is used (fast).
ÖNB volumes (1831-1877, *_ONB.pdf) have NO text layer: pass --ocr and a SMALL page range
(about 15 pages per call; each page takes ~5-6 s). OCR text is cached in
AHExtraction/ocr/<pdf name>/p<NNNN>.txt, so a page is only ever OCR'd once.
Use the output only to FIND pages; read figures from the page image."""
import subprocess, sys, re, os, collections
args = [a for a in sys.argv[1:] if not a.startswith("--")]
ocr = "--ocr" in sys.argv
pdf = args[0]
W = os.path.expanduser("~/mnt/Documents/AHExtraction")
pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
a = int(args[1]) if len(args) > 1 else 1
b = min(int(args[2]) if len(args) > 2 else pages, pages)
KW = [r"waffe", r"gewehr", r"flinte", r"büchse|buchse", r"pistol", r"revolver", r"kanone|geschütz|geschutz", r"lafette",
      r"munition", r"patrone", r"zündhütchen|zundhutchen|zündkapsel", r"geschoss|geschoß|projektil|granate", r"kugel",
      r"schrot", r"pulver|schiesspulver|schießpulver", r"dynamit", r"sprengstoff|sprengmittel", r"zündschnur|zündwaren",
      r"salpeter", r"schwefel", r"säbel|sabel", r"degen|klinge|bajonett|bajonet", r"torpedo", r"kriegs"]
RX = re.compile("|".join(f"({k})" for k in KW), re.I)
EXCL = re.compile(r"schwefelsäure|schwefelsaure|schwefelkies|zündhölz|zundholz|zündwaaren.{0,10}holz|pulverförmig|kaffee|farben", re.I)

def text(p):
    if not ocr:
        return subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout
    d = os.path.join(W, "ocr", os.path.basename(pdf)); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, f"p{p:04d}.txt")
    if not os.path.exists(f):
        img = f"/tmp/fh_{p}"
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "100", "-gray", "-png", "-singlefile", pdf, img])
        subprocess.run(["tesseract", "--tessdata-dir", os.path.join(W, "tessdata"), img + ".png", f[:-4], "-l", "deu+Fraktur"],
                       capture_output=True)
        os.remove(img + ".png")
    return open(f, encoding="utf-8", errors="replace").read()

bulk = None
if not ocr:
    bulk = subprocess.run(["pdftotext", "-layout", "-f", str(a), "-l", str(b), pdf, "-"], capture_output=True, text=True).stdout.split("\f")
for p in range(a, b + 1):
    t = bulk[p - a] if bulk is not None and p - a < len(bulk) else text(p)
    hits = []
    for m in RX.finditer(t):
        ctx = re.sub(r"\s+", " ", t[max(0, m.start() - 40): m.end() + 50])
        if not EXCL.search(ctx):
            hits.append((m.group(0).lower(), ctx))
    if hits:
        print(f"p{p}: {len(hits)} hits {dict(collections.Counter(h[0] for h in hits))}")
        for k, c in hits[:4]:
            print("    ", c[:120])
