#!/usr/bin/env python3
"""Membuat assets/skills.svg: daftar persenjataan (loadout) FLX-01.
Tiap alat jadi pelat armor bersudut potong, satu warna armor per kelompok.

Jalankan dari akar repo: python3 scripts/buat-skills.py
Ubah KELOMPOK di bawah lalu jalankan ulang.
"""
from html import escape
from pathlib import Path

# (slot, judul, keterangan, warna armor, warna teks label, isi)
# Warna teks label lebih terang dari warna armor supaya kontrasnya lolos WCAG AA.
KELOMPOK = [
    ("SENSORS", "Data", "where I started", "#e0393e", "#f26b6f", ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization"]),
    ("MAIN ARMAMENT", "Web", "home these days", "#2f6fe4", "#6b9bf2", ["PHP", "Laravel", "JavaScript", "TypeScript", "React", "Next.js", "MySQL", "Prisma", "Tailwind", "Bootstrap"]),
    ("REACTOR & FRAME", "Server", "keeping it alive", "#f8c630", "#f8c630", ["Linux", "Nginx", "Apache", "Proxmox", "Supervisor", "Git"]),
]

LEBAR, KIRI, KANAN, TINGGI_CHIP, JARAK = 1000, 210, 36, 30, 10
PX_PER_HURUF = 7.7   # perkiraan lebar teks 13px; sengaja agak longgar
POTONG = 8           # ukuran sudut potong pelat


def pelat(x, y, w, h, k=POTONG):
    return f"{x + k},{y} {x + w},{y} {x + w},{y + h - k} {x + w - k},{y + h} {x},{y + h} {x},{y + k}"


baris_svg, y = [], 30
for slot, judul, ket, warna, warna_teks, isi in KELOMPOK:
    x, y_awal, tersusun = KIRI, y, []
    for kata in isi:
        w = int(len(kata) * PX_PER_HURUF + 34)
        if x + w > LEBAR - KANAN:
            x, y = KIRI, y + TINGGI_CHIP + JARAK
        tersusun.append((kata, x, y, w))
        x += w + JARAK
    tinggi = y - y_awal + TINGGI_CHIP
    baris_svg.append(
        f'<g>\n  <rect x="30" y="{y_awal}" width="4" height="{max(tinggi, 52)}" fill="{warna}"/>\n'
        f'  <text class="mono" x="46" y="{y_awal + 11}" font-size="10.5" font-weight="700" fill="{warna_teks}">{escape(slot)}</text>\n'
        f'  <text class="sans" x="46" y="{y_awal + 33}" font-size="19" font-weight="800" fill="#e9eef7">{escape(judul)}</text>\n'
        f'  <text class="sans" x="46" y="{y_awal + 51}" font-size="12" fill="#a3afc6">{escape(ket)}</text>')
    for kata, cx, cy, w in tersusun:
        baris_svg.append(
            f'  <g class="chip"><polygon points="{pelat(cx, cy, w, TINGGI_CHIP)}" fill="{warna}" fill-opacity=".13" stroke="{warna}" stroke-opacity=".75"/>'
            f'<rect x="{cx + 10}" y="{cy + 12}" width="6" height="6" fill="{warna}"/>'
            f'<text class="sans" x="{cx + 24}" y="{cy + 20}" font-size="13" fill="#e9eef7">{escape(kata)}</text></g>')
    baris_svg.append('</g>')
    y = y_awal + max(tinggi, 52) + 24

total = y + 4
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LEBAR} {total}" width="{LEBAR}" height="{total}" role="img" aria-label="Loadout: {escape("; ".join(k[1] + " (" + ", ".join(k[5]) + ")" for k in KELOMPOK))}">
  <style>
    .sans {{ font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif; }}
    .mono {{ font-family: "JetBrains Mono", "Fira Code", ui-monospace, Menlo, Consolas, monospace; letter-spacing: .6px; }}
    .chip {{ animation: muncul .5s ease both; }}
    @keyframes muncul {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .chip {{ animation: none; }} }}
  </style>
  <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1428"/><stop offset="1" stop-color="#0a1020"/></linearGradient></defs>
  <rect width="{LEBAR}" height="{total}" rx="12" fill="url(#bg)"/>
  <rect x=".5" y=".5" width="{LEBAR - 1}" height="{total - 1}" rx="11.5" fill="none" stroke="#1b2742"/>
  {chr(10).join("  " + b if not b.startswith("<g>") and not b.startswith("</g>") else b for b in baris_svg)}
</svg>
'''
Path(__file__).resolve().parent.parent.joinpath("assets", "skills.svg").write_text(svg, encoding="utf-8")
print(f"skills.svg: {LEBAR}x{total}")
