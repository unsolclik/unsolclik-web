#!/usr/bin/env python3
"""Crea una galeria privada per a una família.

Ús:  python3 tools/nova-familia.py "Família Garcia" /ruta/a/les/fotos [--pick 20] [--dies 5]

- Redueix les fotos a 1400 px i hi posa la marca d'aigua unsolclik (vista prèvia).
- Les XIFRA amb el codi (AES-GCM): al repositori públic només hi ha fitxers il·legibles.
  Sense el codi ningú pot veure les fotos ni el nom de la família.
- Les desa a fotos/families/<id>/ (l'id surt del codi, però no permet saber-lo).
- NO s'afegeix res a families.js. T'escriu el codi i l'enllaç per enviar.
Requereix: pip install pillow cryptography
"""
import argparse, datetime, hashlib, io, json, os, re, secrets, sys, unicodedata
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "marca", "logo-blanc.png")
SITE = "https://unsolclik.cat/"

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"^(familia|fam)\s+", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "familia"

def font(size):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
              "C:/Windows/Fonts/arialbd.ttf"]:
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

SALT = b"unsolclik-tria-v1"
ALPHA = "abcdefghjkmnpqrstuvwxyz23456789"   # sense lletres que es confonen (i, l, o, 0, 1)

def keyof(code):
    return hashlib.pbkdf2_hmac("sha256", code.encode(), SALT, 150000, 32)

def dirof(code):
    return hashlib.sha256(("dir:" + code).encode()).hexdigest()[:24]

def enc(key, data):
    iv = secrets.token_bytes(12)
    return iv + AESGCM(key).encrypt(iv, data, None)

def watermark(src, dst, logo, mida=1400):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((mida, mida), Image.LANCZOS)
    if logo is None:
        b = io.BytesIO(); im.save(b, "JPEG", quality=85, optimize=True, progressive=True)
        return b.getvalue()
    W, H = im.size; short = min(W, H)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # mosaic diagonal suau
    tw = int(short * .22); t = logo.resize((tw, int(tw * logo.height / logo.width)), Image.LANCZOS)
    a = t.split()[3].point(lambda v: int(v * .22)); t.putalpha(a)
    t = t.rotate(30, expand=True, resample=Image.BICUBIC)
    for y in range(-t.height, H + t.height, int(t.height * 1.9)):
        off = (y // int(t.height * 1.9)) % 2 * t.width // 2
        for x in range(-t.width + off, W + t.width, int(t.width * 1.5)):
            layer.alpha_composite(t, (x, y))
    # logo central
    cw = int(short * .62); c = logo.resize((cw, int(cw * logo.height / logo.width)), Image.LANCZOS)
    c.putalpha(c.split()[3].point(lambda v: int(v * .68)))
    layer.alpha_composite(c, ((W - c.width) // 2, (H - c.height) // 2))
    # text
    d = ImageDraw.Draw(layer); f = font(max(14, short // 48))
    txt = "VISTA PRÈVIA · unsolclik · L'ORIGINAL ES LLIURA SENSE MARQUES"
    tw2 = d.textlength(txt, font=f)
    d.text(((W - tw2) / 2, (H + c.height) / 2 + short * .03), txt, font=f, fill=(255, 255, 255, 190))
    out = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    b = io.BytesIO(); out.save(b, "JPEG", quality=84, optimize=True, progressive=True)
    return b.getvalue()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nom"); ap.add_argument("carpeta")
    ap.add_argument("--pick", type=int, default=20); ap.add_argument("--dies", type=int, default=5)
    ap.add_argument("--codi-exacte", help="fes servir exactament aquest codi (minúscules)")
    ap.add_argument("--codi", help="prefix del codi (p. ex. nadal003): s'hi afegeixen 4 caràcters a l'atzar")
    ap.add_argument("--mode", choices=["tria", "descarta"], default="tria",
                    help="tria = trien les que volen (vista prèvia); descarta = fotos finals, marquen les que NO volen")
    ap.add_argument("--sense-marca", action="store_true", help="sense marca d'aigua (les fotos es veuen però no es poden baixar)")
    ap.add_argument("--mida", type=int, default=1400, help="costat llarg de la vista (px)")
    a = ap.parse_args()
    files = sorted(f for f in os.listdir(a.carpeta) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")))
    if not files: sys.exit("No hi ha fotos a la carpeta.")
    rnd = lambda n: "".join(secrets.choice(ALPHA) for _ in range(n))
    if a.codi_exacte: code = a.codi_exacte.strip().lower()
    elif a.codi: code = re.sub(r"[^a-z0-9]", "", a.codi.lower()) + "-" + rnd(4)
    else: code = rnd(4) + "-" + rnd(4) + "-" + rnd(4)
    key = keyof(code)
    out = os.path.join(ROOT, "fotos", "families", dirof(code)); os.makedirs(out)
    logo = Image.open(LOGO).convert("RGBA")
    names = []
    for i, f in enumerate(files, 1):
        n = f"{i:02d}.bin"
        open(os.path.join(out, n), "wb").write(enc(key, watermark(os.path.join(a.carpeta, f), None, None if a.sense_marca else logo, a.mida)))
        names.append(n); print(f"  {i:02d}  <-  {f}")
    deadline = (datetime.date.today() + datetime.timedelta(days=a.dies)).isoformat()
    meta = {"name": a.nom, "pick": a.pick, "deadline": deadline, "photos": names, "mode": a.mode,
            "files": files, "watermark": not a.sense_marca}
    open(os.path.join(out, "meta.bin"), "wb").write(enc(key, json.dumps(meta, ensure_ascii=False).encode()))
    print(f"\n{len(names)} fotos xifrades. Data límit: {deadline}")
    print(f"Codi de la galeria:  {code}")
    print(f"Enllaç per a la família:\n  {SITE}tria.html#{code}")
    print("Guarda el codi: no es desa enlloc i sense ell no es poden obrir les fotos.")

if __name__ == "__main__":
    main()
