#!/usr/bin/env python3
import struct, zlib
from pathlib import Path

BASE = Path("/workspace/softrank/peptides-bulk/peptides.co.cr")

def make_png(path: Path, width: int, height: int, bg=(11, 45, 72), fg=(245, 130, 32)):
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    cx, cy = width / 2.0, height / 2.0
    r_out = min(width, height) * 0.34
    r_in = min(width, height) * 0.20
    for y in range(height):
        row = bytearray([0])
        t = y / max(1, height - 1)
        b0, b1, b2 = int(bg[0]*(1-0.2*t)), int(bg[1]*(1-0.2*t)), int(bg[2]*(1-0.15*t))
        for x in range(width):
            dx, dy = x - cx, y - cy
            d2 = dx*dx + dy*dy
            if r_in*r_in <= d2 <= r_out*r_out:
                row.extend(fg)
            elif d2 < (r_in*0.5)**2:
                row.extend((248, 250, 252))
            else:
                row.extend((b0, b1, b2))
        rows.append(bytes(row))
    raw = b"".join(rows)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

for sz in (16, 48, 128):
    make_png(BASE / f"planificador-estabilidad-vial-cr/firefox-ext/icons/icon{sz}.png", sz, sz, (11, 45, 72), (245, 130, 32))
    make_png(BASE / f"verificador-lote-coa-lab-cr/edge-ext/icons/icon{sz}.png", sz, sz, (18, 62, 58), (245, 130, 32))
make_png(BASE / "analizador-secuencia-masa-cr/vscode-ext/icon.png", 128, 128, (22, 52, 84), (245, 130, 32))
make_png(BASE / "screenshots/firefox-estabilidad-1280x800.png", 1280, 800, (11, 45, 72), (245, 130, 32))
make_png(BASE / "screenshots/edge-coa-1280x800.png", 1280, 800, (18, 62, 58), (245, 130, 32))
make_png(BASE / "screenshots/edge-logo-300x300.png", 300, 300, (18, 62, 58), (245, 130, 32))
make_png(BASE / "screenshots/edge-tile-440x280.png", 440, 280, (18, 62, 58), (245, 130, 32))
make_png(BASE / "screenshots/amazon-icon-512x512.png", 512, 512, (11, 45, 72), (245, 130, 32))
make_png(BASE / "screenshots/amazon-feature-1024x500.png", 1024, 500, (11, 45, 72), (245, 130, 32))
make_png(BASE / "screenshots/amazon-phone-1080x1920.png", 1080, 1920, (11, 45, 72), (245, 130, 32))
print("GRAPHICS OK")
