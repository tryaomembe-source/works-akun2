#!/usr/bin/env python3
"""Entry untuk bounty "It Works on My Machine: One Line Excuse".

Program kecil ini tugasnya cuma satu: menuliskan satu baris alasan
ke berkas entry.txt di direktori keluaran. Direktori itu diambil dari
variabel lingkungan MAKEFUN_OUTPUT_DIR bila harness menyediakannya,
dan kalau tidak ada, dipakai /output sebagai cadangan.
"""

import os
from pathlib import Path

# Alasan final: kesepakatan diam-diam antara programmer dan laptopnya.
# Detail spesifik (47 tab, perubahan tiga minggu yang belum di-commit)
# membuat alasannya terasa nyata, bukan sekadar template.
ENTRY = (
    "It works on my machine — we have an understanding: I never close "
    "the 47 tabs or commit the three-week-old changes, and it never "
    "asks what the code actually does."
)


def output_dir() -> Path:
    """Tentukan folder tujuan, buat bila belum ada."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    target = output_dir() / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry ditulis ke {target} ({len(ENTRY)} karakter)")


if __name__ == "__main__":
    main()
