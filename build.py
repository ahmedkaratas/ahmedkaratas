"""assets/ içindeki SVG'leri üretir. Gerekenler:
  pip install fonttools
  npm i @fontsource/unbounded @fontsource/onest
Kullanım: python build.py [node_modules yolu]
"""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

# ───────────── AYARLAR ─────────────
SELAM = "Ahmed Karataş"
SLOGAN = "DevOps mühendisi. AI ile üretiyor, production'da yaşatıyor."
SORU = "Bu fikri production'a çıkar."
CEVAP = ["Ajanlar yazdı, testler geçti.", "Kubernetes'te yayında."]
BUTONLAR = {"web": "ahmed.tr", "linkedin": "LinkedIn", "mail": "E-posta"}
# ───────────────────────────────────

NM = sys.argv[1] if len(sys.argv) > 1 else "node_modules"
def yukle(ad, kalinlik):
    return [TTFont(f"{NM}/@fontsource/{ad}/files/{ad}-{s}-{kalinlik}-normal.woff") for s in ("latin", "latin-ext")]
DISP, BODY, SEMI = yukle("unbounded", 800), yukle("onest", 500), yukle("onest", 600)

INK, ULTRA, ICE, FLARE, PEARL = "#090c18", "#2743ff", "#a5ecff", "#ff5a36", "#f4f5ff"


def harfler(metin, boy, f, x=0, y=0, aralik=0):
    """Metni font bağımsız yollara çevirir: ([(d, x, w)], toplam genişlik)"""
    out, cx = [], x
    for ch in metin:
        for t in f:
            ad = t.getBestCmap().get(ord(ch))
            if ad: break
        else:
            raise SystemExit(f"Fontta olmayan karakter: {ch}")
        s, gs = boy / t["head"].unitsPerEm, t.getGlyphSet()
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[ad].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        w = gs[ad].width * s + aralik
        out.append((pen.getCommands(), cx, w))
        cx += w
    return out, cx - x

def T(m, x, y, boy, f=BODY, renk=PEARL, orta=False, ek=""):
    if orta: x -= harfler(m, boy, f)[1] / 2
    return f'<path fill="{renk}" {ek} d="{"".join(d for d, *_ in harfler(m, boy, f, x, y)[0])}"/>'

GRAD = "".join(f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}"/><stop offset=".45" stop-color="{c}" stop-opacity=".62"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
               for i, c in (("u", ULTRA), ("i", ICE), ("r", FLARE), ("p", "#ffd3e6")))
IRI = f'<linearGradient id="iri" gradientUnits="objectBoundingBox"><stop stop-color="{ICE}"/><stop offset=".4" stop-color="{ULTRA}"/><stop offset=".7" stop-color="{FLARE}"/><stop offset="1" stop-color="#ffd3e6"/><animateTransform attributeName="gradientTransform" type="rotate" from="0 .5 .5" to="360 .5 .5" dur="7s" repeatCount="indefinite"/></linearGradient>'
CSS = """@keyframes a{to{transform:translate(170px,-90px) scale(1.15)}}@keyframes b{to{transform:translate(-210px,70px) scale(.9)}}@keyframes c{to{transform:translate(120px,130px) scale(1.2)}}
.a{animation:a 9s ease-in-out infinite alternate}.b{animation:b 12s ease-in-out infinite alternate}.c{animation:c 10s ease-in-out infinite alternate}"""

def alan():
    b = [("u", "a", 260, 420, 520), ("u", "b", 980, 160, 480), ("r", "b", 830, 560, 400),
         ("i", "c", 420, 60, 330), ("p", "a", 640, 470, 220), ("i", "b", 1130, 430, 250)]
    return f'<rect width="1200" height="600" fill="{INK}"/>' + "".join(
        f'<circle class="{k}" cx="{x}" cy="{y}" r="{r}" fill="url(#{g})"/>' for g, k, x, y, r in b)

def kaydet(ad, w, h, baslik, govde, defs="", css="", r=48):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{baslik}</title>'
         f'<defs><clipPath id="k"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>{defs}</defs>'
         f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
         f'<g clip-path="url(#k)">{govde}</g></svg>')
    os.makedirs("assets", exist_ok=True)
    open(f"assets/{ad}.svg", "w", encoding="utf-8").write(s)

# 1) Hero: hareketli renk alanını kıran sıvı cam rakamlar
ham = harfler("2027", 100, DISP, aralik=-3)[1]
boy = 100 * 1070 / ham
g, w = harfler("2027", boy, DISP, 0, 0, aralik=-3 * boy / 100)
x0 = (1200 - w) / 2 - 8
g, _ = harfler("2027", boy, DISP, x0, 300 + boy * .36, aralik=-3 * boy / 100)
defs = GRAD + ('<linearGradient id="s" x1="0" y1="0" x2=".6" y2="1"><stop stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity=".15"/><stop offset="1" stop-color="#fff" stop-opacity=".8"/></linearGradient>'
               '<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".5"/><stop offset=".55" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity=".28"/></linearGradient>'
               '<filter id="f" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter><filter id="g" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="22"/></filter>')
cam = ""
for i, (d, gx, gw) in enumerate(g):
    defs += f'<clipPath id="d{i}"><path d="{d}"/></clipPath>'
    m = gx + gw / 2
    cam += (f'<path d="{d}" fill="{INK}" opacity=".5" filter="url(#g)" transform="translate(0 26)"/>'
            f'<g clip-path="url(#d{i})"><g transform="translate({m:.0f} 300) scale(-1.5 -1.5) translate({-m:.0f} -300)">{alan()}</g>'
            f'<path d="{d}" fill="url(#v)"/><path d="{d}" fill="none" stroke="#fff" stroke-width="20" opacity=".6" filter="url(#f)"/></g>'
            f'<path d="{d}" fill="none" stroke="url(#s)" stroke-width="2.5"/>')
kaydet("hero", 1200, 600, "2027", alan() + cam + T(SELAM, 56, 92, 50, SEMI) + T(SLOGAN, 56, 552, 37), defs, CSS)

# 2) AI prompt çubuğu
css = "@keyframes y{0%{opacity:0}.5%,86%{opacity:1}90%,100%{opacity:0}}.y{animation:y 11s linear infinite backwards}@keyframes n{50%{transform:scale(1.09)}}.n{transform-origin:1068px 118px;animation:n 2.4s ease-in-out infinite}"
q, qw = harfler(SORU, 50, BODY, 104, 136)
b = f'<rect width="1200" height="400" fill="{INK}"/><rect x="48" y="46" width="1104" height="144" rx="72" fill="none" stroke="url(#iri)" stroke-width="16" opacity=".55" filter="url(#f)"/><rect x="48" y="46" width="1104" height="144" rx="72" fill="#151a2c" stroke="url(#iri)" stroke-width="4"/>'
b += "".join(f'<path class="y" style="animation-delay:{.5+i*.055:.2f}s" fill="{PEARL}" d="{d}"/>' for i, (d, *_) in enumerate(q) if d)
b += f'<g class="n"><circle cx="1068" cy="118" r="46" fill="{PEARL}"/><path d="M1068 138v-40m-18 18l18-18 18 18" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'
n = 0
for r, satir in enumerate(CEVAP):
    x = 104
    for kel in satir.split(" "):
        p, kw = harfler(kel + " ", 50, SEMI, x, 274 + r * 68)
        b += f'<path class="y" style="animation-delay:{2.3+n*.16:.2f}s" fill="{ICE if r else PEARL}" d="{"".join(d for d, *_ in p)}"/>'
        x += kw; n += 1
kaydet("prompt", 1200, 400, f"{SORU} {' '.join(CEVAP)}", b, IRI + '<filter id="f" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="16"/></filter>', css)

# 3) Ajan ağı
cx, cy = 300, 225
b = f'<rect width="600" height="600" fill="#dfe6ff"/><circle class="a" cx="180" cy="120" r="330" fill="url(#i)"/><circle class="b" cx="560" cy="380" r="260" fill="url(#p)"/>'
for i in range(6):
    a = math.radians(i * 60 + 12); R = 172 if i % 2 else 150
    x, y = cx + R * 1.28 * math.cos(a), cy + R * math.sin(a)
    yol = f"M{cx} {cy}Q{(cx+x)/2+30*math.sin(a):.0f} {(cy+y)/2-40*math.cos(a):.0f} {x:.0f} {y:.0f}"
    b += (f'<path d="{yol}" fill="none" stroke="{ULTRA}" stroke-width="3" opacity=".35"/>'
          f'<circle r="8" fill="{FLARE}"><animateMotion dur="{2.2+i*.3:.1f}s" repeatCount="indefinite" path="{yol}" keyPoints="{"0;1" if i%2 else "1;0"}" keyTimes="0;1" calcMode="linear"/></circle>'
          f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{30 if i%2 else 22}" fill="#fff" stroke="{ULTRA}" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{ULTRA}"/>')
b += f'<circle class="o" cx="{cx}" cy="{cy}" r="66" fill="{ULTRA}" opacity=".2"/><circle cx="{cx}" cy="{cy}" r="62" fill="url(#orb)"/>'
b += T("AI Agents", 44, 500, 58, SEMI, INK) + T("İçerik seçen küratörler", 46, 554, 36, BODY, "#33406f")
kaydet("agents", 600, 600, "AI Agents: içerik seçen küratörler", b,
       GRAD + f'<radialGradient id="orb" cx=".35" cy=".28" r=".85"><stop stop-color="#fff"/><stop offset=".3" stop-color="{ICE}"/><stop offset=".7" stop-color="{ULTRA}"/><stop offset="1" stop-color="{INK}"/></radialGradient>',
       CSS + f"@keyframes o{{to{{transform:scale(1.7);opacity:0}}}}.o{{transform-origin:{cx}px {cy}px;animation:o 2.4s ease-out infinite}}", 56)

# 4) Kubernetes: rolling update yapan pod ızgarası
b = f'<rect width="600" height="600" fill="{FLARE}"/><circle class="b" cx="520" cy="60" r="330" fill="url(#p)"/>'
for r in range(4):
    for c in range(6):
        x, y, d = 48 + c * 86, 52 + r * 90, (r * 6 + c) * .22
        b += (f'<rect x="{x}" y="{y}" width="72" height="72" rx="20" fill="#fff" fill-opacity=".28"/>'
              f'<g class="p" style="transform-origin:{x+36}px {y+36}px;animation-delay:{d:.2f}s"><rect x="{x}" y="{y}" width="72" height="72" rx="20" fill="#fff"/>'
              f'<path d="M{x+22} {y+37}l10 10 19-21" fill="none" stroke="{FLARE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>')
b += T("Kubernetes", 44, 500, 58, SEMI, INK) + T("Kesintisiz production", 46, 554, 36, BODY, "#3a0f08")
kaydet("kubernetes", 600, 600, "Kubernetes: kesintisiz production", b, GRAD, CSS + "@keyframes p{0%,82%,100%{transform:scale(1);opacity:1}88%{transform:scale(.25);opacity:0}94%{transform:scale(1.1);opacity:1}}.p{animation:p 7s ease-in-out infinite}", 56)

# 5) Butonlar
for ad, m in BUTONLAR.items():
    w = harfler(m, 32, SEMI)[1] + 112
    kaydet(f"btn-{ad}", round(w), 84, m, f'<rect x="3" y="3" width="{w-6:.0f}" height="78" rx="39" fill="{INK}" stroke="url(#iri)" stroke-width="4"/>' + T(m, 36, 53, 32, SEMI)
           + f'<path d="M{w-56:.0f} 51l18-18m-15 0h15v15" fill="none" stroke="{ICE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>', IRI, r=42)
print("assets/ hazır")
