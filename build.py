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
SELAM = "Merhaba, ben"
ISIM = "AHMED"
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
ham = harfler(ISIM, 100, DISP, aralik=-3)[1]
boy = 100 * 1070 / ham
g, w = harfler(ISIM, boy, DISP, 0, 0, aralik=-3 * boy / 100)
x0 = (1200 - w) / 2 - 8
g, _ = harfler(ISIM, boy, DISP, x0, 300 + boy * .36, aralik=-3 * boy / 100)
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
defs += '<linearGradient id="sh"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="tum"><path d="' + "".join(d for d, *_ in g) + '"/></clipPath>'
cam += '<g clip-path="url(#tum)"><rect class="sh" x="-420" y="60" width="240" height="480" fill="url(#sh)"/></g>'
CSS_H = CSS + "@keyframes sh{0%,35%{transform:skewX(-18deg)}75%,100%{transform:translateX(1900px) skewX(-18deg)}}.sh{animation:sh 6s ease-in-out infinite}"
kaydet("hero", 1200, 600, f"{SELAM} {ISIM}. {SLOGAN}", alan() + cam + T(SELAM, 56, 92, 50, SEMI) + T(SLOGAN, 56, 552, 37), defs, CSS_H)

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

# 5) AI ekibi: iki ajan aynı anda çalışıyor
EKIP = [("Claude", "#f0936f", ["Planı çıkardı", "API'yi yazdı", "PR'ı açtı"]),
        ("Codex", ICE, ["Testleri yazdı", "Hatayı yakaladı", "PR'ı onayladı"])]
DONGU = "@keyframes y{0%{opacity:0}2%,88%{opacity:1}92%,100%{opacity:0}}.y{animation:y 10s linear infinite backwards}"
b = f'<rect width="1200" height="560" fill="{INK}"/><g opacity=".6"><circle class="a" cx="140" cy="560" r="420" fill="url(#r)"/><circle class="b" cx="1080" cy="40" r="440" fill="url(#u)"/></g>'
for k, (ad, renk, isler) in enumerate(EKIP):
    x = 40 + k * 570
    b += f'<rect x="{x}" y="40" width="550" height="480" rx="40" fill="#0f1424" fill-opacity=".82" stroke="#fff" stroke-opacity=".16" stroke-width="2"/>'
    b += f'<circle class="n" style="transform-origin:{x+66}px 112px" cx="{x+66}" cy="112" r="20" fill="{renk}"/>' + T(ad, x + 106, 131, 54, SEMI, PEARL)
    for j, m in enumerate(isler):
        y, d = 238 + j * 92, .5 + j * 1.8 + k * .9
        b += f'<rect x="{x+46}" y="{y-32}" width="40" height="40" rx="13" fill="none" stroke="#aeb8dc" stroke-opacity=".5" stroke-width="3"/>'
        b += f'<g class="y" style="animation-delay:{d:.1f}s"><rect x="{x+44}" y="{y-34}" width="44" height="44" rx="14" fill="{renk}"/><path d="M{x+56} {y-12}l8 8 14-16" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' + T(m, x + 112, y + 4, 44, BODY) + "</g>"
kaydet("team", 1200, 560, "; ".join(f"{a}: {', '.join(l)}" for a, _, l in EKIP), b, GRAD, CSS + DONGU + "@keyframes n{50%{transform:scale(1.3)}}.n{animation:n 1.8s ease-in-out infinite}")

# 6) Deploy hattı
ADIM = ["Fikir", "Kod", "Test", "Deploy", "Canlı"]
b = f'<rect width="1200" height="260" fill="{INK}"/><path d="M130 100H1070" stroke="#26304f" stroke-width="10" stroke-linecap="round"/><path class="h" d="M130 100H1070" stroke="url(#hat)" stroke-width="10" stroke-linecap="round" pathLength="100"/>'
for i, m in enumerate(ADIM):
    x = 130 + i * 235
    b += f'<circle cx="{x}" cy="100" r="42" fill="#151a2c" stroke="#3a4670" stroke-width="4"/><g class="y" style="animation-delay:{.3+i*1.25:.2f}s"><circle cx="{x}" cy="100" r="44" fill="{FLARE if i == 4 else PEARL}"/><path d="M{x-17} 101l12 12 23-26" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>' + T(m, x, 208, 44, SEMI, PEARL, True)
kaydet("pipeline", 1200, 260, " → ".join(ADIM), b, f'<linearGradient id="hat" gradientUnits="userSpaceOnUse" x1="130" y1="0" x2="1070" y2="0"><stop stop-color="{ICE}"/><stop offset=".5" stop-color="{ULTRA}"/><stop offset="1" stop-color="{FLARE}"/></linearGradient>',
       DONGU + ".h{stroke-dasharray:100 200;animation:h 10s linear infinite}@keyframes h{0%,3%{stroke-dashoffset:100}53%,88%{stroke-dashoffset:0;opacity:1}92%,100%{stroke-dashoffset:0;opacity:0}}")

# 7) Proje kartları
FL = "@keyframes u{to{transform:translateY(-12px)}}.u{animation:u 2.2s ease-in-out infinite alternate}"
def kart(ad, baslik, alt, zemin, yazi, alt_renk, cizim, css="", isik="i"):
    b = f'<rect width="600" height="380" fill="{zemin}"/><circle class="b" cx="520" cy="60" r="300" fill="url(#{isik})" opacity=".8"/>{cizim}'
    b += T(baslik, 40, 288, 52, SEMI, yazi) + T(alt, 41, 338, 33, BODY, alt_renk)
    b += f'<circle cx="68" cy="68" r="28" fill="{yazi}"/><path d="M59 77l18-18m-15 0h15v15" fill="none" stroke="{zemin}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    kaydet(ad, 600, 380, f"{baslik}: {alt}", b, GRAD, CSS + FL + css, 52)

katman = "".join(f'<g class="u" style="animation-delay:{-i*.5}s"><path d="M430 {196-i*36}l116-46-116-46-116 46z" fill="#fff" fill-opacity="{.28+i*.3}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/></g>' for i in range(3))
kart("p-mastermedya", "Master Medya", "Self-hosted uygulama platformu", ULTRA, "#ffffff", "#dfe6ff", katman)
kart("p-watchme", "Watch Me", "App Store'da iOS uygulaması", INK, PEARL, "#aeb8dc",
     f'<rect x="296" y="42" width="260" height="156" rx="30" fill="#151a2c" stroke="#fff" stroke-opacity=".35" stroke-width="3"/><circle class="o" cx="426" cy="112" r="38" fill="{FLARE}" opacity=".5"/><circle cx="426" cy="112" r="38" fill="{PEARL}"/><path d="M416 94l28 18-28 18z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M326 176h200" stroke="#fff" stroke-opacity=".25" stroke-width="6" stroke-linecap="round"/><path class="il" d="M326 176h200" stroke="{FLARE}" stroke-width="6" stroke-linecap="round" pathLength="100"/>',
     "@keyframes o{to{transform:scale(1.7);opacity:0}}.o{transform-origin:426px 112px;animation:o 2s ease-out infinite}@keyframes il{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.il{stroke-dasharray:100 200;animation:il 8s linear infinite}", "r")
kare = "".join(f'<g class="u" style="animation-delay:{-i*.7}s"><rect x="{300+i*88}" y="{62+(i%2)*18}" width="76" height="118" rx="18" fill="{c}"/><path d="M{322+i*88} {122+(i%2)*18}l11 11 21-24" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>' for i, c in enumerate((ULTRA, FLARE, INK)))
kart("p-postbot", "post-bot", "İçeriği AI ajanları seçiyor", "#dfe6ff", INK, "#33406f", kare, isik="p")
yol = "M300 178C340 60 400 200 440 116S520 60 548 84"
kart("p-sanalika", "Sanalika Yol Tarifi", "Hedefe en kısa güzergâh", FLARE, INK, "#3a0f08",
     f'<path d="{yol}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 20"/><circle cx="300" cy="178" r="13" fill="{INK}"/><path d="M548 88c-24-26-28-36-28-46a28 28 0 0156 0c0 10-4 20-28 46z" fill="{INK}"/><circle cx="548" cy="42" r="10" fill="#fff"/><circle r="14" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" path="{yol}" keyPoints="0;1;1" keyTimes="0;.8;1" calcMode="linear"/></circle>', isik="p")

# 8) Butonlar
for ad, m in BUTONLAR.items():
    w = harfler(m, 32, SEMI)[1] + 112
    kaydet(f"btn-{ad}", round(w), 84, m, f'<rect x="3" y="3" width="{w-6:.0f}" height="78" rx="39" fill="{INK}" stroke="url(#iri)" stroke-width="4"/>' + T(m, 36, 53, 32, SEMI)
           + f'<path d="M{w-56:.0f} 51l18-18m-15 0h15v15" fill="none" stroke="{ICE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>', IRI, r=42)
print("assets/ hazır")
