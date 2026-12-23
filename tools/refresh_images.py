#!/usr/bin/env python3
"""Apply an image-review file (tools/image_review_*.json) to web/img/ and data/images.json.

Usage: python3 tools/refresh_images.py tools/image_review_2026_12.json [--approve]
Needs network access to the public PMC Open Access bucket, Pillow and pdfimages (poppler-utils).

Why the PDFs: the JPEG files in the bucket are scaled down to about 600-800 px, while the same figures are usually
embedded in the article PDF at 1000-2000 px.
New images get status "candidate" and are not shown. With --approve (only after the owner has approved them) they
become "approved" and the images listed under "retire" become "rejected". Running it twice gives the same result.
"""
import json, pathlib, re, subprocess, sys, tempfile, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops

ROOT = pathlib.Path(__file__).resolve().parent.parent
S3 = "https://pmc-oa-opendata.s3.amazonaws.com"
XL = "{http://www.w3.org/1999/xlink}href"
MIN_SIDE, MAX_SIDE = 500, 1600
OK_LIC = re.compile(r"creativecommons\.org/(?:licenses/(by|by-sa)/([0-9.]+)|publicdomain/zero/)", re.I)
TMP = pathlib.Path(tempfile.mkdtemp(prefix="tumtul-img-"))
_art = {}

def get(url):
    with urllib.request.urlopen(url, timeout=90) as r: return r.read()

def text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""

def article(pmcid):
    if pmcid in _art: return _art[pmcid]
    listing = get(f"{S3}/?" + urllib.parse.urlencode({"list-type": "2", "prefix": f"{pmcid}.", "max-keys": "1000"})).decode()
    keys = re.findall(r"<Key>([^<]+)</Key>", listing)
    xml = max(k for k in keys if k.endswith(".xml")); ver = xml.split("/")[0]
    root = ET.fromstring(get(f"{S3}/{xml}"))
    lic = root.find(".//permissions/license")
    blob = " ".join([lic.get(XL) or ""] + [f"{e.get(XL) or ''} {e.text or ''}" for e in lic.iter()]) if lic is not None else ""
    m = OK_LIC.search(blob)
    if not m: raise SystemExit(f"{pmcid}: no CC BY / CC BY-SA / CC0 licence found")
    kind, num = (m.group(1) or "").lower(), m.group(2)
    au = [f"{text(c.find('name/surname')).title() if text(c.find('name/surname')).isupper() else text(c.find('name/surname'))} {text(c.find('name/given-names'))[:1]}"
          for c in root.findall(".//article-meta//contrib[@contrib-type='author']") if c.find("name/surname") is not None]
    _art[pmcid] = {"keys": [k for k in keys if k.startswith(ver + "/")], "root": root,
                   "licence": f"CC {kind.upper()} {num}" if kind else "CC0 1.0",
                   "licence_url": f"https://creativecommons.org/licenses/{kind}/{num}/" if kind else "https://creativecommons.org/publicdomain/zero/1.0/",
                   "title": text(root.find(".//article-title")), "journal": text(root.find(".//journal-title")).split(" : ")[0],
                   "year": text(root.find(".//pub-date/year")), "doi": text(root.find(".//article-id[@pub-id-type='doi']")),
                   "author": ", ".join(au[:3]) + (" et al." if len(au) > 3 else "")}
    return _art[pmcid]

def pdf_image(pmcid, index):
    d = TMP / pmcid
    if not d.exists():
        d.mkdir(); key = next(k for k in article(pmcid)["keys"] if re.search(r"/PMC\d+\.\d+\.pdf$", k))
        (d / "a.pdf").write_bytes(get(f"{S3}/{key}"))
        subprocess.run(["pdfimages", "-png", str(d / "a.pdf"), str(d / "i")], check=True)
    return Image.open(d / f"i-{index:03d}.png").convert("RGB")

def fig_image(pmcid, n):
    a = article(pmcid); stem = pathlib.PurePosixPath(list(a["root"].iter("fig"))[n - 1].find(".//graphic").get(XL)).stem
    p = TMP / f"{pmcid}-f{n}"
    p.write_bytes(get(f"{S3}/" + next(k for k in a["keys"] if pathlib.PurePosixPath(k).stem == stem and k.endswith(".jpg"))))
    return Image.open(p).convert("RGB")

def trim_white(im):
    """Remove a plain white frame around the radiograph."""
    mask = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
    # a row/column belongs to the frame when at least 98% of it is white
    W, H = im.size
    cols = [v / 255 for v in mask.resize((W, 1), Image.BOX).tobytes()]; rows = [v / 255 for v in mask.resize((1, H), Image.BOX).tobytes()]
    xs = [i for i, v in enumerate(cols) if v > .02]; ys = [i for i, v in enumerate(rows) if v > .02]
    return im.crop((xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)) if xs and ys else im

def crop(im, c):
    W, H = im.size
    return im.crop((round(c[0] * W), round(c[1] * H), round(c[2] * W), round(c[3] * H))) if c else im

def save(im, name):
    im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    if max(im.size) < MIN_SIDE: raise SystemExit(f"{name}: {im.size} below {MIN_SIDE}px")
    im.save(ROOT / "web/img" / f"{name}.jpg", quality=86, optimize=True, progressive=True); print(f"{name:36s} {im.size}")

def main(spec_path, approve):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    reg_p = ROOT / "data/images.json"; reg = json.loads(reg_p.read_text(encoding="utf-8")); images = reg["images"]
    rec = {r["file"][4:-4]: r for rs in images.values() for r in rs}
    with ThreadPoolExecutor(4) as ex:  # fetch and unpack each article once, in parallel
        list(ex.map(lambda p: pdf_image(*p), {s["pdf"][0]: s["pdf"] for s in [*spec["upgrade"].values(), *spec["add"]] if "pdf" in s}.values()))
    for name, s in spec["upgrade"].items():
        if s["pdf"][0] not in rec[name]["repository"]: raise SystemExit(f"{name}: source differs from the registry")
        im = pdf_image(*s["pdf"])
        if s.get("aspect"): im = im.resize((im.width, round(im.width / s["aspect"])), Image.LANCZOS)  # PDF stores it with non-square pixels
        save(trim_white(im), name)
        rec[name]["changes"] = "diambil dari PDF artikel (resolusi lebih tinggi), bingkai dipotong, diperkecil"
        rec[name]["caption_id"] = s.get("caption_id", rec[name]["caption_id"])
    for name in spec["trim"]:
        p = ROOT / "web/img" / f"{name}.jpg"; im = Image.open(p).convert("RGB"); t = trim_white(im)
        if t.size != im.size: save(t, name)
        if "bingkai" not in rec[name]["changes"]: rec[name]["changes"] += ", bingkai putih dipotong"
    for name, cap in spec["captions"].items(): rec[name]["caption_id"] = cap
    for s in spec["add"]:
        name = s["file"]; ent = name.rsplit("-", 1)[0]; pmcid = (s.get("pdf") or s["fig"])[0]; a = article(pmcid)
        im = pdf_image(*s["pdf"]) if "pdf" in s else fig_image(*s["fig"])
        save(trim_white(crop(im, s.get("crop"))), name)
        new = {"file": f"img/{name}.jpg", "caption_id": s["caption_id"],
               "source_title": f'{a["title"]} ({a["journal"]}, {a["year"]}), {s["label"]}', "source_url": f'https://doi.org/{a["doi"]}',
               "author": a["author"], "repository": f'{a["journal"]} via PubMed Central ({pmcid})', "licence": a["licence"],
               "licence_url": a["licence_url"], "changes": s.get("changes") or ("dipotong ke panel radiograf, diperkecil" if s.get("crop") else "diperkecil"),
               "status": "approved" if approve else rec.get(name, {}).get("status", "candidate")}
        if name in rec: rec[name].update(new)
        else: images.setdefault(ent, []).append(new); rec[name] = new
    if approve:
        for name in spec["retire"]: rec[name]["status"] = "rejected"
    for ent, rs in images.items():
        n = sum(r["status"] == "approved" for r in rs)
        if n > 3: raise SystemExit(f"{ent}: {n} approved images, at most 3 allowed")
    reg["images"] = dict(sorted(images.items())); reg["version"] = "0.4.0"
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main(sys.argv[1], "--approve" in sys.argv[2:])
