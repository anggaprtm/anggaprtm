#!/usr/bin/env python3
"""Membuat assets/tile-*.svg: ubin modul bergaya tabel periodik.

Jalankan dari akar repo: python3 scripts/buat-tile.py
"""
from html import escape
from pathlib import Path

# (berkas, simbol, nomor, nama, keterangan kecil)
MODUL = [
    ("ruang", "Ru", 1, "Ruang", "booking & jadwal"),
    ("surat", "Su", 2, "Surat", "register & e-office"),
    ("ormawa", "Or", 3, "Ormawa", "SIK & dana"),
    ("presensi", "Pr", 4, "Presensi", "pegawai & lembur"),
    ("denah", "De", 5, "Denah", "gedung & K3"),
    ("arsip", "Ar", 6, "Arsip", "dokumen digital"),
    ("zoom", "Zo", 7, "Zoom", "pool host"),
    ("asisten", "As", 8, "Asisten", "bot & AI"),
]

TEMPLAT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 112" width="96" height="112" role="img" aria-label="{nama}: {ket}">
  <style>
    .mono {{ font-family: "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace; }}
    .sans {{ font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif; }}
    .ubin {{ animation: apung 4.5s ease-in-out infinite; animation-delay: {tunda}s; }}
    @keyframes apung {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-4px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .ubin {{ animation: none; }} }}
  </style>
  <g class="ubin">
    <rect x="3" y="3" width="90" height="106" rx="12" fill="#1d0f17" stroke="#741847" stroke-width="2"/>
    <rect x="3" y="3" width="90" height="30" rx="12" fill="#741847" opacity=".35"/>
    <text class="mono" x="12" y="21" font-size="12" fill="#e08ab8">{nomor}</text>
    <text class="sans" x="48" y="62" font-size="32" font-weight="800" fill="#f6edf1" text-anchor="middle">{simbol}</text>
    <text class="sans" x="48" y="82" font-size="12" font-weight="700" fill="#e08ab8" text-anchor="middle">{nama}</text>
    <text class="sans" x="48" y="98" font-size="8.5" fill="#bfa4b2" text-anchor="middle">{ket}</text>
  </g>
</svg>
"""

tujuan = Path(__file__).resolve().parent.parent / "assets"
for i, (berkas, simbol, nomor, nama, ket) in enumerate(MODUL):
    (tujuan / f"tile-{berkas}.svg").write_text(
        TEMPLAT.format(simbol=escape(simbol), nomor=nomor, nama=escape(nama), ket=escape(ket), tunda=round(i * -.55, 2)), encoding="utf-8")
print(f"{len(MODUL)} ubin ditulis ke {tujuan}")
