#!/usr/bin/env python3
"""Membuat assets/header.svg: layar kokpit mobile suit FLX-01 "Felix",
mecha bertipe kucing rancangan sendiri, wordmark ANGGA, dan urutan peluncuran.

Jalankan dari mana saja: python3 scripts/buat-header.py
Ubah READOUT di bawah lalu jalankan ulang.

Catatan teknis: GitHub menampilkan SVG lewat <img>, jadi tidak ada JavaScript
atau hover. Semua gerak memakai CSS dan SMIL, yang tetap jalan di <img>.
Teks monospace diberi textLength supaya lebarnya sama di font apa pun.
"""
from html import escape
from pathlib import Path

# ---------------------------------------------------------------- palet
# Tiga warna armor (putih, biru, merah) + kuning untuk V-fin dan aksen,
# hijau-toska hanya untuk mata/sensor yang "menyala".
BG, PANEL, GARIS = "#060a14", "#0a1020", "#1b2742"
TEKS, REDUP = "#e9eef7", "#8d9ab4"
PUTIH, PUTIH_GELAP, BIRU, BIRU_TUA, MERAH, KUNING, VISOR = (
    "#eef2f8", "#c3cddd", "#2f6fe4", "#1d4aa8", "#e0393e", "#f8c630", "#5eead4")
TINTA = "#0a1020"
BIRU_TEKS = "#6b9bf2"   # biru armor terlalu gelap untuk teks kecil (kontras < 4.5)
MONO = '"JetBrains Mono","Fira Code",ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace'
SANS = '"Inter","Segoe UI",system-ui,-apple-system,sans-serif'

W, H = 1000, 400

# ---------------------------------------------------------------- wordmark ANSI Shadow
WORDMARK = [
    " █████╗ ███╗   ██╗ ██████╗  ██████╗  █████╗ ",
    "██╔══██╗████╗  ██║██╔════╝ ██╔════╝ ██╔══██╗",
    "███████║██╔██╗ ██║██║  ███╗██║  ███╗███████║",
    "██╔══██║██║╚██╗██║██║   ██║██║   ██║██╔══██║",
    "██║  ██║██║ ╚████║╚██████╔╝╚██████╔╝██║  ██║",
    "╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝",
]
ARAH = {"═": "kk", "║": "ab", "╗": "kb", "╔": "nb", "╝": "ka", "╚": "na"}


def wordmark(x0, y0, cw, ch):
    blok, bayang = [], []
    for r, s in enumerate(WORDMARK):
        c = 0
        while c < len(s):
            if s[c] == "█":
                awal = c
                while c < len(s) and s[c] == "█":
                    c += 1
                blok.append(f'<rect x="{x0 + awal * cw:.1f}" y="{y0 + r * ch:.1f}" width="{(c - awal) * cw:.1f}" height="{ch:.1f}"/>')
                continue
            if s[c] in ARAH:
                tx, ty = x0 + c * cw + cw / 2, y0 + r * ch + ch / 2
                kiri, kanan = x0 + c * cw, x0 + (c + 1) * cw
                atas, bawah = y0 + r * ch, y0 + (r + 1) * ch
                a = ARAH[s[c]]
                d = []
                if a == "kk":
                    d.append(f"M{kiri:.1f} {ty:.1f}H{kanan:.1f}")
                if a == "ab":
                    d.append(f"M{tx:.1f} {atas:.1f}V{bawah:.1f}")
                if a in ("kb", "ka"):
                    d.append(f"M{kiri:.1f} {ty:.1f}H{tx:.1f}")
                if a in ("nb", "na"):
                    d.append(f"M{kanan:.1f} {ty:.1f}H{tx:.1f}")
                if a in ("kb", "nb"):
                    d.append(f"M{tx:.1f} {ty:.1f}V{bawah:.1f}")
                if a in ("ka", "na"):
                    d.append(f"M{tx:.1f} {ty:.1f}V{atas:.1f}")
                bayang.append("".join(d))
            c += 1
    return "".join(blok), " ".join(bayang)


def teks_mono(x, y, isi, warna, ukuran=13, lebar=7.8, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{ukuran}" fill="{warna}" '
            f'textLength="{len(isi) * lebar:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve"{extra}>{escape(isi)}</text>')


# ---------------------------------------------------------------- kepala mecha kucing
def cermin(titik, sumbu=200):
    return [(2 * sumbu - x, y) for x, y in titik]


def poligon(titik, isi, extra=""):
    pts = " ".join(f"{x:g},{y:g}" for x, y in titik)
    return f'<polygon points="{pts}" fill="{isi}"{extra}/>'


def kepala():
    """Kepala FLX-01: telinga kucing berarmor, V-fin kuning, visor mata kucing,
    pelat mulut dengan ventilasi, dan antena kumis. Simetris terhadap x=200."""
    garis = f' stroke="{TINTA}" stroke-width="2.4" stroke-linejoin="round"'
    g = []
    # antena kumis, di belakang kepala
    for y_ujung, y_akar in ((206, 222), (226, 232), (248, 242)):
        g.append(f'<path d="M122 {y_akar} L46 {y_ujung} M278 {y_akar} L354 {y_ujung}" stroke="{KUNING}" stroke-width="3" stroke-linecap="round"/>')
    g.append(f'<g fill="{KUNING}"><circle cx="46" cy="206" r="3.2"/><circle cx="46" cy="226" r="3.2"/><circle cx="46" cy="248" r="3.2"/>'
             f'<circle cx="354" cy="206" r="3.2"/><circle cx="354" cy="226" r="3.2"/><circle cx="354" cy="248" r="3.2"/></g>')
    # telinga
    telinga = [(108, 176), (92, 66), (170, 124)]
    dalam = [(118, 160), (104, 92), (154, 128)]
    for t in (telinga, cermin(telinga)):
        g.append(poligon(t, PUTIH, garis))
    for t in (dalam, cermin(dalam)):
        g.append(poligon(t, BIRU))
    # leher dan kerah
    g.append(poligon([(158, 298), (242, 298), (256, 334), (144, 334)], BIRU_TUA, garis))
    g.append(f'<path d="M168 310H232M164 322H236" stroke="{TINTA}" stroke-width="2" opacity=".6"/>')
    # helm utama
    g.append(f'<path d="M138 120 Q200 92 262 120 L292 172 L294 236 L264 286 L136 286 L106 236 L108 172 Z" fill="{PUTIH}"{garis}/>')
    # bayangan sisi kanan (cahaya dari kiri atas)
    g.append(f'<path d="M232 108 Q252 112 262 120 L292 172 L294 236 L264 286 L236 286 L250 236 L248 172 Z" fill="{PUTIH_GELAP}" opacity=".55"/>')
    # pelat pipi biru
    pipi = [(108, 172), (138, 182), (144, 262), (128, 284), (106, 236)]
    for t in (pipi, cermin(pipi)):
        g.append(poligon(t, BIRU, garis))
    # garis sambungan armor
    g.append(f'<path d="M142 122 L156 170 M258 122 L244 170 M150 172 H250 M200 104 V128" stroke="#8394b3" stroke-width="1.6" fill="none"/>')
    # V-fin dan jambul
    for bilah in ([(196, 146), (136, 66), (146, 62), (202, 130)], cermin([(196, 146), (136, 66), (146, 62), (202, 130)])):
        g.append(poligon(bilah, KUNING, f' stroke="{TINTA}" stroke-width="2" stroke-linejoin="round"'))
    g.append(poligon([(186, 126), (214, 126), (218, 146), (200, 158), (182, 146)], MERAH, garis))
    g.append(f'<circle class="sensor" cx="200" cy="140" r="4.6" fill="{VISOR}"/>')
    # visor gelap
    g.append(f'<path d="M120 178 L280 178 L274 212 L126 212 Z" fill="{TINTA}"/>')
    # mata kucing (dengan pupil celah) dalam satu grup yang bisa berkedip
    mata_kiri = "M134 197 Q152 174 186 188 Q170 210 134 197 Z"
    mata_kanan = "M266 197 Q248 174 214 188 Q230 210 266 197 Z"
    g.append(f'<g class="mata"><g filter="url(#nyala)" fill="{VISOR}"><path d="{mata_kiri}"/><path d="{mata_kanan}"/></g>'
             f'<g fill="{TINTA}"><ellipse cx="163" cy="193" rx="2.4" ry="8"/><ellipse cx="237" cy="193" rx="2.4" ry="8"/></g>'
             f'<g fill="#fff" opacity=".85"><circle cx="156" cy="188" r="2"/><circle cx="230" cy="188" r="2"/></g></g>')
    # hidung dan mulut "w"
    g.append(poligon([(193, 220), (207, 220), (200, 229)], MERAH))
    g.append(f'<path d="M186 236 Q193 243 200 236 Q207 243 214 236" stroke="{TINTA}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    # pelat mulut dengan ventilasi
    g.append(f'<path d="M176 248 H224 L220 274 H180 Z" fill="{PUTIH_GELAP}"{garis}/>')
    g.append(f'<path d="M188 254 V268 M196 254 V268 M204 254 V268 M212 254 V268" stroke="{TINTA}" stroke-width="3" stroke-linecap="round"/>')
    # dagu merah
    g.append(poligon([(146, 286), (254, 286), (234, 304), (166, 304)], MERAH, garis))
    return "".join(g)


# ---------------------------------------------------------------- urutan peluncuran
# (label, isi sebagai daftar (teks, warna))
READOUT = [
    ("SYS", [("all systems nominal", TEKS), ("   OK", VISOR)]),
    ("PILOT", [("angga", TEKS), ("  a.k.a. ", REDUP), ("felix-d-cat", KUNING)]),
    ("ROUTE", [("data science ", TEKS), ("──▶ ", REDUP), ("full-stack developer", TEKS)]),
    ("FUEL", [("coffee: ", REDUP), ("enough", TEKS), ("   cat: ", REDUP), ("on board", TEKS)]),
]
CW = 7.8


def susun():
    hx, hy = 200, 196          # pusat bidik kepala
    wx, wy, wcw, wch = 404, 92, 12.6, 15.0
    blok, bayang = wordmark(wx, wy, wcw, wch)
    lebar_wm = len(WORDMARK[0]) * wcw

    baris = []
    t = 1.0
    for i, (label, isi) in enumerate(READOUT):
        y = 240 + i * 22
        bagian = [teks_mono(406, y, label, BIRU_TEKS if label != "SYS" else VISOR, extra=' font-weight="700"'),
                  teks_mono(406 + 7 * CW, y, "▸", KUNING)]
        x = 406 + 9 * CW
        for teks, warna in isi:
            bagian.append(teks_mono(x, y, teks, warna))
            x += len(teks) * CW
        baris.append(f'<g class="muncul" style="animation-delay:{t:.2f}s">{"".join(bagian)}</g>')
        t += 0.55
    t_luncur = t + 0.3

    lebar_jendela = W - 24
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Cockpit feed of FLX-01 Felix, a cat-type mobile suit. Pilot: Angga, a.k.a. felix-d-cat. From data science to full-stack developer. Launching.">
  <defs>
    <linearGradient id="latar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1428"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>
    <radialGradient id="sorot" cx=".2" cy=".5" r=".42"><stop offset="0" stop-color="{BIRU}" stop-opacity=".22"/><stop offset="1" stop-color="{BIRU}" stop-opacity="0"/></radialGradient>
    <linearGradient id="kilap" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="160" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="{KUNING}" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="{wx - 220} 0;{wx + lebar_wm + 60:.0f} 0;{wx + lebar_wm + 60:.0f} 0" keyTimes="0;.35;1" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="sinar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{VISOR}" stop-opacity="0"/><stop offset=".85" stop-color="{VISOR}" stop-opacity=".16"/><stop offset="1" stop-color="{VISOR}" stop-opacity=".7"/>
    </linearGradient>
    <filter id="nyala" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <pattern id="hazard" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="16" height="16" fill="{TINTA}"/><rect width="8" height="16" fill="{KUNING}"/></pattern>
    <pattern id="garis-pindai" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".22"/></pattern>
    <clipPath id="jendela"><rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" rx="10"/></clipPath>
    <clipPath id="area-kepala"><rect x="30" y="54" width="350" height="296"/></clipPath>
  </defs>
  <style>
    text {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    .bidik {{ transform-origin: {hx}px {hy}px; animation: putar 24s linear infinite; }}
    .bidik2 {{ transform-origin: {hx}px {hy}px; animation: putar 16s linear infinite reverse; }}
    @keyframes putar {{ to {{ transform: rotate(360deg); }} }}
    .mata {{ transform-origin: 200px 194px; animation: kedip 5s infinite; }}
    @keyframes kedip {{ 0%, 91%, 97%, 100% {{ transform: scaleY(1); }} 94% {{ transform: scaleY(.08); }} }}
    .sensor {{ animation: denyut 2.2s ease-in-out infinite; }}
    .denyut {{ animation: denyut 1.6s ease-in-out infinite; }}
    @keyframes denyut {{ 0%, 100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
    .pindai {{ animation: pindai 5s cubic-bezier(.4,0,.6,1) infinite; }}
    @keyframes pindai {{ 0% {{ transform: translateY(0); opacity: 0; }} 8% {{ opacity: 1; }} 70% {{ opacity: 1; }} 80%, 100% {{ transform: translateY(300px); opacity: 0; }} }}
    .masuk {{ opacity: 0; animation: masuk .7s cubic-bezier(.2,.8,.2,1) .2s forwards; }}
    @keyframes masuk {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    .muncul {{ opacity: 0; animation: muncul .25s ease-out forwards; }}
    @keyframes muncul {{ to {{ opacity: 1; }} }}
    .luncur {{ opacity: 0; animation: muncul .2s {t_luncur:.2f}s forwards, kedip-teks 1.2s {t_luncur + 0.2:.2f}s steps(1) 4; }}
    @keyframes kedip-teks {{ 50% {{ opacity: .25; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .masuk, .muncul, .luncur {{ animation: none; opacity: 1; }}
      .pindai {{ display: none; }}
      .bidik, .bidik2, .mata, .sensor, .denyut {{ animation: none; }}
    }}
  </style>

  <rect width="{W}" height="{H}" rx="16" fill="{BG}"/>
  <g clip-path="url(#jendela)">
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#latar)"/>
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#sorot)"/>

    <!-- bilah judul kokpit -->
    <rect x="12" y="12" width="{lebar_jendela}" height="34" fill="#080d1a"/>
    <path d="M12 46.5H{W - 12}" stroke="{GARIS}"/>
    <rect x="12" y="12" width="8" height="34" fill="{MERAH}"/>
    {teks_mono(32, 33, "FLX-01 // COCKPIT FEED", TEKS, ukuran=12, lebar=7.2, extra=' font-weight="700"')}
    {teks_mono(W / 2 - 9 * 7.2, 33, "cam: main monitor", REDUP, ukuran=12, lebar=7.2)}
    <g class="denyut"><circle cx="{W - 118}" cy="29" r="4.5" fill="{MERAH}"/></g>
    {teks_mono(W - 106, 33, "REC  zsh", REDUP, ukuran=11, lebar=6.6)}

    <!-- kepala mecha kucing + bidikan HUD -->
    <g clip-path="url(#area-kepala)">
      <circle class="bidik" cx="{hx}" cy="{hy}" r="150" fill="none" stroke="{BIRU}" stroke-opacity=".5" stroke-width="1.4" stroke-dasharray="3 9 40 9"/>
      <circle class="bidik2" cx="{hx}" cy="{hy}" r="132" fill="none" stroke="{KUNING}" stroke-opacity=".35" stroke-width="1" stroke-dasharray="1 6"/>
      <g class="masuk">{kepala()}</g>
      <rect class="pindai" x="30" y="24" width="350" height="34" fill="url(#sinar)"/>
    </g>
    <!-- sudut bidikan -->
    <path d="M40 68V58H54 M360 58H370V68 M370 330V340H356 M54 340H40V330" fill="none" stroke="{VISOR}" stroke-width="2"/>
    {teks_mono(44, 352, "TARGET LOCK: felix-d-cat", VISOR, ukuran=10.5, lebar=6.3)}

    <!-- pemisah -->
    <path d="M388 66V346" stroke="{GARIS}" stroke-dasharray="2 5"/>

    <!-- label unit -->
    {teks_mono(406, 76, "MOBILE SUIT", REDUP, ukuran=12, lebar=7.2)}
    {teks_mono(406 + 12 * 7.2, 76, "FLX-01 FELIX", KUNING, ukuran=12, lebar=7.2, extra=' font-weight="700"')}
    {teks_mono(406 + 25 * 7.2, 76, "· cat-type · full-stack spec", REDUP, ukuran=12, lebar=7.2)}

    <!-- wordmark: bayangan biru, blok putih, kilap kuning -->
    <path d="{bayang}" fill="none" stroke="{BIRU}" stroke-width="1.8" stroke-linecap="square"/>
    <g fill="{PUTIH}">{blok}</g>
    <g fill="url(#kilap)">{blok}</g>
    <rect x="{wx}" y="{wy + 6 * wch + 8}" width="{lebar_wm:.0f}" height="4" fill="{BIRU}"/>
    <rect x="{wx + lebar_wm * .62:.0f}" y="{wy + 6 * wch + 8}" width="{lebar_wm * .28:.0f}" height="4" fill="{MERAH}"/>
    <rect x="{wx + lebar_wm * .9:.0f}" y="{wy + 6 * wch + 8}" width="{lebar_wm * .1:.0f}" height="4" fill="{KUNING}"/>

    <!-- urutan peluncuran -->
    {"".join(baris)}
    <text class="luncur sans" x="406" y="338" font-size="21" font-weight="800" fill="{KUNING}">FLX-01 Felix, launching!</text>

    <!-- bilah status dek katapel -->
    <rect x="12" y="{H - 44}" width="{lebar_jendela}" height="32" fill="#080d1a"/>
    <path d="M12 {H - 44.5}H{W - 12}" stroke="{GARIS}"/>
    <rect x="12" y="{H - 44}" width="92" height="32" fill="url(#hazard)"/>
    {teks_mono(120, H - 23, "CATAPULT", REDUP, ukuran=12, lebar=7.2)}
    {teks_mono(120 + 9 * 7.2, H - 23, "READY", VISOR, ukuran=12, lebar=7.2, extra=' font-weight="700"')}
    {teks_mono(260, H - 23, "⎇ main", TEKS, ukuran=12, lebar=7.2)}
    {teks_mono(W - 250, H - 23, "Asia/Jakarta", REDUP, ukuran=12, lebar=7.2)}
    {teks_mono(W - 140, H - 23, "pilot =^.^=", TEKS, ukuran=12, lebar=7.2)}

    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#garis-pindai)" pointer-events="none"/>
  </g>
  <rect x="12.5" y="12.5" width="{lebar_jendela - 1}" height="{H - 25}" rx="10" fill="none" stroke="{GARIS}"/>
</svg>
'''
    return svg


if __name__ == "__main__":
    svg = susun()
    tujuan = Path(__file__).resolve().parent.parent / "assets" / "header.svg"
    tujuan.write_text(svg, encoding="utf-8")
    print(f"header.svg: {W}x{H}, {len(svg) // 1024} KB")
