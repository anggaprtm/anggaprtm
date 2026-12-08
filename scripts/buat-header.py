#!/usr/bin/env python3
"""Membuat assets/header.svg: jendela terminal dengan potret kucing ASCII,
wordmark ANGGA bergaya ANSI Shadow, dan baris perintah yang mengetik sendiri.

Jalankan dari mana saja: python3 scripts/buat-header.py
Ubah PERINTAH di bawah lalu jalankan ulang.

Catatan teknis: GitHub menampilkan SVG lewat <img>, jadi tidak ada JavaScript
atau hover. Semua gerak memakai CSS dan SMIL, yang tetap jalan di <img>.
Teks monospace diberi textLength supaya lebarnya sama di font apa pun.
"""
import math
from html import escape
from pathlib import Path

# ---------------------------------------------------------------- palet
BG, PANEL, GARIS = "#07080c", "#0c0e14", "#1f2430"
TEKS, REDUP = "#e6e8ef", "#7d8496"
CYAN, UNGU, PINK, HIJAU, KUNING = "#67e8f9", "#a78bfa", "#f472b6", "#86efac", "#fcd34d"
MONO = '"JetBrains Mono","Fira Code",ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace'

W, H = 1000, 400

# ---------------------------------------------------------------- potret kucing ASCII
KOLOM, BARIS = 50, 28
RAMP = " .:-=+*#%@"


def dalam_segitiga(px, py, a, b, c):
    def s(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = s((px, py), a, b), s((px, py), b, c), s((px, py), c, a)
    neg = d1 < 0 or d2 < 0 or d3 < 0
    pos = d1 > 0 or d2 > 0 or d3 > 0
    return not (neg and pos)


MATA = [(-0.34, 0.10), (0.34, 0.10)]
MATA_RX, MATA_RY = 0.17, 0.115


def di_mata(x, y):
    """Mata berbentuk almond: irisan dua lingkaran."""
    for mx, my in MATA:
        dx, dy = (x - mx) / MATA_RX, (y - my) / MATA_RY
        if dx * dx + dy * dy * (1 + 0.6 * dx * dx) < 1:
            return True
    return False


def kecerahan(x, y):
    """x, y dalam [-1, 1]; y ke bawah. Kembalikan angka 0..1, satu karakter
    (untuk garis seperti kumis), atau None untuk sel kosong."""
    # kepala: elips dengan pipi agak mengembang
    pipi = 0.07 * math.exp(-((y - 0.42) / 0.16) ** 2)
    hx, hy = x / (0.84 + pipi), (y - 0.24) / 0.64
    r2 = hx * hx + hy * hy
    telinga = (dalam_segitiga(x, y, (-0.84, 0.02), (-0.64, -0.96), (-0.14, -0.34)) or
               dalam_segitiga(x, y, (0.84, 0.02), (0.64, -0.96), (0.14, -0.34)))
    telinga_dalam = (dalam_segitiga(x, y, (-0.70, -0.12), (-0.61, -0.74), (-0.30, -0.36)) or
                     dalam_segitiga(x, y, (0.70, -0.12), (0.61, -0.74), (0.30, -0.36)))
    # kumis: dua garis tiap sisi, menjulur keluar kepala
    for sisi in (-1, 1):
        for k in (0, 1):
            ax = abs(x)
            if 0.64 < ax < 1.04:
                yy = 0.40 + k * 0.10 + (ax - 0.64) * (-0.22 + k * 0.36)
                if abs(y - yy) < 0.032 and sisi * x > 0:
                    return "-" if abs(y - yy) < 0.02 else "_"
    if r2 > 1 and not telinga:
        return None
    if telinga_dalam:
        return 0.22
    if telinga and r2 > 1:
        return 0.78 - 0.30 * (y + 0.96)
    if di_mata(x, y):
        return " "          # diisi lapisan mata yang bisa berkedip
    # garis tepi mata: sedikit lebih gelap
    for mx, my in MATA:
        dx, dy = (x - mx) / (MATA_RX + 0.05), (y - my) / (MATA_RY + 0.05)
        if dx * dx + dy * dy < 1:
            return 0.12
    # hidung, lalu mulut "w"
    if dalam_segitiga(x, y, (-0.08, 0.34), (0.08, 0.34), (0.0, 0.43)):
        return "v" if y > 0.39 else "="
    for sisi in (-1, 1):
        if abs(math.hypot(x - sisi * 0.075, y - 0.45) - 0.075) < 0.03 and y > 0.46:
            return "u" if abs(x - sisi * 0.075) < 0.04 else "."
    # loreng di dahi
    for gx in (-0.13, 0.0, 0.13):
        if abs(x - gx) < 0.028 and -0.34 + abs(gx) < y < -0.14:
            return 0.08
    # bayangan kubah, cahaya dari kiri atas
    z = math.sqrt(max(0.0, 1 - r2))
    terang = max(0.0, -0.40 * hx - 0.45 * hy + 0.80 * z)
    return 0.26 + 0.74 * min(1.0, terang)


def koordinat(c, r):
    return ((c + 0.5) / KOLOM * 2 - 1) * 1.08, (r + 0.5) / BARIS * 2.0 - 1.02


def potret():
    baris = []
    for r in range(BARIS):
        s = ""
        for c in range(KOLOM):
            v = kecerahan(*koordinat(c, r))
            if v is None:
                s += " "
            elif isinstance(v, str):
                s += v
            else:
                s += RAMP[min(len(RAMP) - 1, max(1, int(round(v * (len(RAMP) - 1)))))]
        baris.append(s)
    return baris


def sel_mata():
    """Sel yang termasuk mata, dikelompokkan per mata: {indeks: [(kolom, baris)]}."""
    hasil = {0: [], 1: []}
    for r in range(BARIS):
        for c in range(KOLOM):
            x, y = koordinat(c, r)
            if di_mata(x, y):
                hasil[0 if x < 0 else 1].append((c, r))
    return hasil


# ---------------------------------------------------------------- wordmark ANSI Shadow
WORDMARK = [
    " █████╗ ███╗   ██╗ ██████╗  ██████╗  █████╗ ",
    "██╔══██╗████╗  ██║██╔════╝ ██╔════╝ ██╔══██╗",
    "███████║██╔██╗ ██║██║  ███╗██║  ███╗███████║",
    "██╔══██║██║╚██╗██║██║   ██║██║   ██║██╔══██║",
    "██║  ██║██║ ╚████║╚██████╔╝╚██████╔╝██║  ██║",
    "╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝",
]
# arah garis tiap karakter bayangan: kiri, kanan, atas, bawah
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


# ---------------------------------------------------------------- baris terminal
# (perintah, keluaran sebagai daftar (teks, warna))
PERINTAH = [
    ("whoami", [("angga", TEKS), ("  ·  a.k.a. ", REDUP), ("felix-d-cat", PINK)]),
    ("cat ~/jalur.txt", [("data science ", UNGU), ("──▶ ", REDUP), ("full-stack developer", CYAN)]),
    ("purr --status", [("● ", HIJAU), ("online", TEKS), ("   kopi: ", REDUP), ("cukup", KUNING), ("   kucing: ", REDUP), ("dielus", PINK)]),
]

CW = 9.0          # lebar satu karakter mono 15px, dipaksa lewat textLength


def teks_mono(x, y, isi, warna, ukuran=15, kelas="", lebar=CW, extra=""):
    k = f' class="{kelas}"' if kelas else ""
    return (f'<text{k} x="{x:.1f}" y="{y:.1f}" font-size="{ukuran}" fill="{warna}" '
            f'textLength="{len(isi) * lebar:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve"{extra}>{escape(isi)}</text>')


def susun():
    css, isi = [], []

    # --- potret
    px, py, pcw, plh = 42, 76, 6.0, 10.4
    rows = potret()
    mata = sel_mata()
    potret_svg = []
    for r, s in enumerate(rows):
        potret_svg.append(
            f'<text class="baris" style="animation-delay:{0.05 * r:.2f}s" x="{px}" y="{py + r * plh:.1f}" '
            f'font-size="10.4" textLength="{KOLOM * pcw:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(s)}</text>')
    # mata: terbuka (@ cyan, pupil celah vertikal) dan tertutup (garis) bergantian
    mata_buka, mata_tutup = [], []

    def sel(c, r, ch):
        return (f'<text x="{px + c * pcw:.1f}" y="{py + r * plh:.1f}" font-size="10.4" '
                f'textLength="{pcw:.1f}" lengthAdjust="spacingAndGlyphs">{ch}</text>')
    for cells in mata.values():
        kolom = sorted({c for c, _ in cells})
        baris_ = sorted({r for _, r in cells})
        kol_tengah, bar_tengah = kolom[len(kolom) // 2], baris_[len(baris_) // 2]
        for c, r in cells:
            if c != kol_tengah:
                mata_buka.append(sel(c, r, "@" if r == bar_tengah else "#"))
        for c in kolom:
            mata_tutup.append(sel(c, bar_tengah, "-"))

    lebar_potret = KOLOM * pcw
    tinggi_potret = BARIS * plh

    # --- wordmark
    wx, wy, wcw, wch = 404, 64, 12.6, 15.0
    blok, bayang = wordmark(wx, wy, wcw, wch)
    lebar_wm = len(WORDMARK[0]) * wcw

    # --- terminal
    tx, ty, lh = 406, 214, 22
    baris_term = []
    t = 1.4                    # detik mulai mengetik
    for i, (cmd, out) in enumerate(PERINTAH):
        y = ty + i * 2 * lh
        n = len(cmd)
        per = 0.07
        x_cmd = tx + 2 * CW
        baris_term.append(teks_mono(tx, y, "❯", PINK, extra=f' class="muncul" style="animation-delay:{t - 0.25:.2f}s"'))
        # tiap huruf muncul bergiliran, kursor ikut bergeser
        for j, huruf in enumerate(cmd):
            if huruf != " ":
                baris_term.append(teks_mono(x_cmd + j * CW, y, huruf, TEKS,
                                            extra=f' class="huruf" style="animation-delay:{t + j * per:.2f}s"'))
        baris_term.append(
            f'<rect class="kursor-ketik" style="--n:{n};--d:{n * per:.2f}s;animation-delay:{t:.2f}s;'
            f'animation-timing-function:steps({n},end)" x="{x_cmd:.1f}" y="{y - 14:.1f}" width="{CW:.1f}" height="18" fill="{CYAN}"/>')
        t += n * per + 0.35
        # keluaran
        x = tx + 2 * CW
        spans = []
        for teks, warna in out:
            spans.append(teks_mono(x, y + lh, teks, warna))
            x += len(teks) * CW
        baris_term.append(f'<g class="muncul" style="animation-delay:{t:.2f}s">{"".join(spans)}</g>')
        t += 0.5
    y_akhir = ty + len(PERINTAH) * 2 * lh
    baris_term.append(f'<g class="muncul" style="animation-delay:{t:.2f}s">{teks_mono(tx, y_akhir, "❯", PINK)}'
                      f'<rect class="kedip" x="{tx + 2 * CW:.1f}" y="{y_akhir - 14:.1f}" width="{CW:.1f}" height="18" fill="{CYAN}"/></g>')

    css.append(f"""
    text {{ font-family: {MONO}; }}
    .baris {{ fill: url(#aurora); opacity: 0; animation: baris .45s ease-out forwards; }}
    @keyframes baris {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
    .pindai {{ animation: pindai 5.5s cubic-bezier(.4,0,.6,1) infinite; }}
    @keyframes pindai {{ 0% {{ transform: translateY(0); opacity: 0; }} 8% {{ opacity: 1; }} 70% {{ opacity: 1; }} 80%, 100% {{ transform: translateY({tinggi_potret:.0f}px); opacity: 0; }} }}
    .mata-buka {{ animation: buka 5s infinite; }}
    .mata-tutup {{ opacity: 0; animation: tutup 5s infinite; }}
    @keyframes buka {{ 0%, 90%, 96%, 100% {{ opacity: 1; }} 92%, 94% {{ opacity: 0; }} }}
    @keyframes tutup {{ 0%, 90%, 96%, 100% {{ opacity: 0; }} 92%, 94% {{ opacity: 1; }} }}
    .glitch-a, .glitch-b {{ opacity: 0; mix-blend-mode: screen; }}
    .glitch-a {{ animation: glitch-a 7s steps(1) infinite; }}
    .glitch-b {{ animation: glitch-b 7s steps(1) infinite; }}
    @keyframes glitch-a {{ 0%, 86%, 91%, 100% {{ opacity: 0; transform: none; }} 87% {{ opacity: .85; transform: translate(-4px, -1px); }} 88.5% {{ opacity: .85; transform: translate(3px, 1px); }} 90% {{ opacity: .6; transform: translate(-2px, 0); }} }}
    @keyframes glitch-b {{ 0%, 86%, 91%, 100% {{ opacity: 0; transform: none; }} 87% {{ opacity: .85; transform: translate(4px, 1px); }} 88.5% {{ opacity: .85; transform: translate(-3px, -1px); }} 90% {{ opacity: .6; transform: translate(2px, 0); }} }}
    .utama {{ animation: utama 7s steps(1) infinite; }}
    @keyframes utama {{ 0%, 86%, 91%, 100% {{ transform: none; }} 87% {{ transform: translate(1px, 0); }} 88.5% {{ transform: translate(-1px, 0); }} }}
    .muncul {{ opacity: 0; animation: muncul .3s ease-out forwards; }}
    @keyframes muncul {{ to {{ opacity: 1; }} }}
    .huruf {{ opacity: 0; animation: muncul .01s linear forwards; }}
    .kursor-ketik {{ opacity: 0; animation-name: ketik; animation-duration: var(--d); }}
    @keyframes ketik {{ from {{ opacity: 1; transform: translateX(0); }} to {{ opacity: 1; transform: translateX(calc(var(--n) * {CW}px)); }} }}
    .kedip {{ animation: kedip 1.05s steps(1) infinite; }}
    @keyframes kedip {{ 50% {{ opacity: 0; }} }}
    .denyut {{ animation: denyut 2.2s ease-in-out infinite; }}
    @keyframes denyut {{ 0%, 100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .baris, .muncul, .huruf {{ animation: none; opacity: 1; }}
      .kursor-ketik, .pindai, .glitch-a, .glitch-b {{ display: none; }}
      .utama, .mata-buka, .mata-tutup, .kedip, .denyut {{ animation: none; }}
    }}""")

    lebar_jendela = W - 24
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal felix-d-cat: potret kucing ASCII, nama ANGGA, a.k.a. felix-d-cat, dari data science menjadi full-stack developer.">
  <defs>
    <linearGradient id="aurora" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0" spreadMethod="reflect">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".3" stop-color="{UNGU}"/><stop offset=".55" stop-color="{PINK}"/><stop offset=".8" stop-color="{UNGU}"/><stop offset="1" stop-color="{CYAN}"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W} 0" dur="9s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="wm" gradientUnits="userSpaceOnUse" x1="{wx}" y1="{wy}" x2="{wx + lebar_wm:.0f}" y2="{wy + 6 * wch:.0f}">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{UNGU}"/><stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <linearGradient id="kilap" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="160" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="{wx - 220} 0;{wx + lebar_wm + 60:.0f} 0;{wx + lebar_wm + 60:.0f} 0" keyTimes="0;.35;1" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="sinar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".85" stop-color="{CYAN}" stop-opacity=".22"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".9"/>
    </linearGradient>
    <radialGradient id="cahaya" cx=".22" cy=".45" r=".5">
      <stop offset="0" stop-color="{UNGU}" stop-opacity=".16"/><stop offset="1" stop-color="{UNGU}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cahaya2" cx=".85" cy=".2" r=".45">
      <stop offset="0" stop-color="{CYAN}" stop-opacity=".09"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="garis-pindai" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".28"/></pattern>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{GARIS}" stroke-width=".6" opacity=".55"/></pattern>
    <clipPath id="jendela"><rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" rx="14"/></clipPath>
    <clipPath id="area-potret"><rect x="{px - 4}" y="{py - 12}" width="{lebar_potret + 8:.0f}" height="{tinggi_potret + 6:.0f}"/></clipPath>
  </defs>
  <style>{"".join(css)}
  </style>

  <rect width="{W}" height="{H}" rx="20" fill="{BG}"/>
  <g clip-path="url(#jendela)">
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="{PANEL}"/>
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#grid)"/>
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#cahaya)"/>
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#cahaya2)"/>

    <!-- bilah judul -->
    <rect x="12" y="12" width="{lebar_jendela}" height="34" fill="#0a0c11"/>
    <path d="M12 46.5H{W - 12}" stroke="{GARIS}"/>
    <circle cx="36" cy="29" r="5.5" fill="#ff5f57"/><circle cx="54" cy="29" r="5.5" fill="#febc2e"/><circle cx="72" cy="29" r="5.5" fill="#28c840"/>
    {teks_mono(W / 2 - 13 * 7.2, 33, "felix-d-cat@github: ~", REDUP, ukuran=12, lebar=7.2)}
    <g class="denyut">{teks_mono(W - 132, 33, "● LIVE", HIJAU, ukuran=11, lebar=6.6)}</g>
    {teks_mono(W - 82, 33, "zsh", REDUP, ukuran=11, lebar=6.6)}

    <!-- potret kucing ASCII -->
    <g clip-path="url(#area-potret)">
      <g class="utama">{"".join(potret_svg)}</g>
      <g class="mata-buka" fill="{CYAN}" font-weight="700">{"".join(mata_buka)}</g>
      <g class="mata-tutup" fill="{CYAN}" font-weight="700">{"".join(mata_tutup)}</g>
      <rect class="pindai" x="{px - 4}" y="{py - 40}" width="{lebar_potret + 8:.0f}" height="34" fill="url(#sinar)"/>
    </g>
    {teks_mono(px, py + tinggi_potret + 8, "[ felix-d-cat.ascii · 50×28 ]", REDUP, ukuran=11, lebar=6.6)}

    <!-- pemisah vertikal -->
    <path d="M378 70V352" stroke="{GARIS}" stroke-dasharray="2 5"/>

    <!-- wordmark: bayangan, blok, kilap, glitch -->
    <path d="{bayang}" fill="none" stroke="{UNGU}" stroke-opacity=".55" stroke-width="1.6" stroke-linecap="square"/>
    <g class="glitch-a" fill="{CYAN}">{blok}</g>
    <g class="glitch-b" fill="{PINK}">{blok}</g>
    <g class="utama" fill="url(#wm)">{blok}</g>
    <g fill="url(#kilap)">{blok}</g>
    {teks_mono(wx + 2, wy + 6 * wch + 22, "full-stack developer  ·  ex data science  ·  cat person", REDUP, ukuran=13, lebar=7.8)}

    <!-- terminal -->
    {"".join(baris_term)}

    <!-- bilah status ala tmux -->
    <rect x="12" y="{H - 44}" width="{lebar_jendela}" height="32" fill="#0a0c11"/>
    <path d="M12 {H - 44.5}H{W - 12}" stroke="{GARIS}"/>
    <rect x="12" y="{H - 44}" width="96" height="32" fill="{PINK}"/>
    {teks_mono(26, H - 23, "=^.^= 0", BG, ukuran=12, lebar=7.2, extra=' font-weight="700"')}
    {teks_mono(124, H - 23, "profil", TEKS, ukuran=12, lebar=7.2)}
    {teks_mono(184, H - 23, "⎇ main", UNGU, ukuran=12, lebar=7.2)}
    {teks_mono(W - 300, H - 23, "Asia/Jakarta", REDUP, ukuran=12, lebar=7.2)}
    {teks_mono(W - 196, H - 23, "purr", PINK, ukuran=12, lebar=7.2)}
    <rect x="{W - 158}" y="{H - 33}" width="80" height="10" rx="5" fill="{GARIS}"/>
    <rect x="{W - 158}" y="{H - 33}" width="76" height="10" rx="5" fill="url(#wm)"/>
    {teks_mono(W - 70, H - 23, "98%", TEKS, ukuran=12, lebar=7.2)}

    <!-- garis pindai CRT di atas segalanya -->
    <rect x="12" y="12" width="{lebar_jendela}" height="{H - 24}" fill="url(#garis-pindai)" pointer-events="none"/>
  </g>
  <rect x="12.5" y="12.5" width="{lebar_jendela - 1}" height="{H - 25}" rx="14" fill="none" stroke="{GARIS}"/>
</svg>
'''
    return svg, rows


if __name__ == "__main__":
    svg, rows = susun()
    tujuan = Path(__file__).resolve().parent.parent / "assets" / "header.svg"
    tujuan.write_text(svg, encoding="utf-8")
    print("\n".join(rows))
    print(f"header.svg: {W}x{H}, {len(svg) // 1024} KB")
