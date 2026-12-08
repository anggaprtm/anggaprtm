#!/usr/bin/env python3
"""Membuat assets/skills.svg: kartu peralatan berkelompok bergaya tapak kucing.

Jalankan dari akar repo: python3 scripts/buat-skills.py
Ubah KELOMPOK di bawah lalu jalankan ulang.
"""
from html import escape
from pathlib import Path

# (judul, keterangan, warna aksen, isi)
KELOMPOK = [
    ("Data", "where I started", "#f472b6", ["Python", "SQL", "Statistics", "Machine Learning", "Data Visualization"]),
    ("Web", "home these days", "#a78bfa", ["PHP", "Laravel", "JavaScript", "TypeScript", "React", "Next.js", "MySQL", "Prisma", "Tailwind", "Bootstrap"]),
    ("Server", "keeping it alive", "#67e8f9", ["Linux", "Nginx", "Apache", "Proxmox", "Supervisor", "Git"]),
]

LEBAR, KIRI, KANAN, TINGGI_CHIP, JARAK = 1000, 190, 36, 30, 10
PX_PER_HURUF = 7.7   # perkiraan lebar teks 13px; sengaja agak longgar

baris_svg, y = [], 28
for judul, ket, warna, isi in KELOMPOK:
    x, y_awal, tersusun = KIRI, y, []
    for kata in isi:
        w = int(len(kata) * PX_PER_HURUF + 38)
        if x + w > LEBAR - KANAN:
            x, y = KIRI, y + TINGGI_CHIP + JARAK
        tersusun.append((kata, x, y, w))
        x += w + JARAK
    tinggi = y - y_awal + TINGGI_CHIP
    baris_svg.append(f'<g>\n  <text class="sans" x="34" y="{y_awal + 14}" font-size="19" font-weight="800" fill="#e6e8ef">{escape(judul)}</text>\n'
                     f'  <text class="sans" x="34" y="{y_awal + 33}" font-size="12" fill="{warna}" font-family="JetBrains Mono,Fira Code,ui-monospace,Menlo,Consolas,monospace">// {escape(ket)}</text>')
    for kata, cx, cy, w in tersusun:
        baris_svg.append(f'  <g class="chip"><rect x="{cx}" y="{cy}" width="{w}" height="{TINGGI_CHIP}" rx="15" fill="{warna}" fill-opacity=".14" stroke="{warna}" stroke-opacity=".7"/>'
                         f'<circle cx="{cx + 14}" cy="{cy + 15}" r="3" fill="{warna}"/>'
                         f'<text class="sans" x="{cx + 24}" y="{cy + 20}" font-size="13" fill="#e6e8ef">{escape(kata)}</text></g>')
    baris_svg.append('</g>')
    y = y_awal + max(tinggi, 44) + 22

total = y + 6
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LEBAR} {total}" width="{LEBAR}" height="{total}" role="img" aria-label="Tools: {escape("; ".join(k[0] + " (" + ", ".join(k[3]) + ")" for k in KELOMPOK))}">
  <style>
    .sans {{ font-family: "Inter", "Plus Jakarta Sans", "Segoe UI", system-ui, -apple-system, sans-serif; }}
    .chip {{ animation: muncul .6s ease both; }}
    @keyframes muncul {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .chip {{ animation: none; }} }}
  </style>
  <defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#1f2430" stroke-width=".6" opacity=".55"/></pattern></defs>
  <rect width="{LEBAR}" height="{total}" rx="18" fill="#0c0e14"/>
  <rect width="{LEBAR}" height="{total}" rx="18" fill="url(#grid)"/>
  <rect x=".5" y=".5" width="{LEBAR - 1}" height="{total - 1}" rx="17.5" fill="none" stroke="#1f2430"/>
  {chr(10).join("  " + b if not b.startswith("<g>") and not b.startswith("</g>") else b for b in baris_svg)}
</svg>
'''
Path(__file__).resolve().parent.parent.joinpath("assets", "skills.svg").write_text(svg, encoding="utf-8")
print(f"skills.svg: {LEBAR}x{total}")
