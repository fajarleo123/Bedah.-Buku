#!/usr/bin/env python3
"""Periksa naskah bedah buku: durasi, hook, kelengkapan ide, porsi Budi, panjang shot."""
import re, sys

TEMPO = 2.3  # kata per detik; ukur ulang dari audio asli
WAJIB = ["CERITA", "MAKSUD", "TAPI", "PANCINGAN"]

def kata(t): return re.findall(r"\w[\w'-]*", t)

def baca(path):
    judul, bagian, sub, blok = None, None, None, []
    for baris in open(path, encoding="utf-8"):
        b = baris.strip()
        if b.startswith("Buku:"): judul = b[5:].strip()
        elif b.startswith("### "): sub = b[4:].strip().upper()
        elif b.startswith("## "): bagian, sub = b[3:].strip(), None
        elif b.startswith("[V:"): blok.append([bagian, sub, b, ""])
        elif b and bagian and not b.startswith("#"):
            if not blok or blok[-1][:2] != [bagian, sub]: blok.append([bagian, sub, None, ""])
            blok[-1][3] += " " + b
    return judul, blok

def main():
    if len(sys.argv) != 2: sys.exit("Pakai: cek_naskah.py naskah.md")
    judul, blok = baca(sys.argv[1])
    gagal, ingat = [], []
    n = lambda bs: sum(len(kata(b[3])) for b in bs)
    total = n(blok)
    if not total: sys.exit("GAGAL: naskah kosong")
    menit = total / TEMPO / 60
    print(f"{total} kata, perkiraan {menit:.1f} menit, {len(blok)} blok visual")
    if not 20 <= menit <= 25: ingat.append(f"durasi {menit:.1f} menit, target 20-25")

    hook = [b for b in blok if b[0].upper().startswith("HOOK")]
    if not hook: gagal.append("tidak ada bagian HOOK")
    elif not judul: gagal.append("baris 'Buku: ...' belum diisi")
    else:
        teks = " ".join(kata(" ".join(b[3] for b in hook).lower()))
        pos = teks.find(" ".join(kata(judul.lower())))
        if pos < 0: gagal.append("nama buku tidak disebut di HOOK")
        else:
            dtk = len(teks[:pos].split()) / TEMPO
            print(f"Nama buku disebut sekitar detik {dtk:.0f}")
            if dtk > 22: gagal.append(f"nama buku baru muncul di detik {dtk:.0f}, target sekitar 15")

    ide = list(dict.fromkeys(b[0] for b in blok if b[0].upper().startswith("IDE")))
    if not 6 <= len(ide) <= 8: ingat.append(f"ada {len(ide)} ide, target 6-8")
    for i in ide:
        ada = {b[1] for b in blok if b[0] == i and b[3].strip()}
        kurang = [w for w in WAJIB if w not in ada]
        if i == ide[-1] and "PANCINGAN" in kurang: kurang.remove("PANCINGAN")
        if kurang: gagal.append(f"{i}: belum ada {', '.join(kurang)}")
    if not any(b[0].upper().startswith("PENUTUP") for b in blok): gagal.append("tidak ada PENUTUP")

    porsi = n([b for b in blok if b[1] == "BUDI"]) / total
    print(f"Porsi bagian Budi {porsi:.0%}")
    if porsi > .10: gagal.append(f"porsi Budi {porsi:.0%}, maksimal 10%")
    ide_budi = list(dict.fromkeys(b[0] for b in blok if b[1] == "BUDI"))
    if len(ide_budi) != 1: gagal.append(f"bagian BUDI ada di {len(ide_budi)} ide, harus tepat 1")
    for nama in ("HOOK", "PENUTUP"):
        isi = " ".join(b[3] for b in blok if b[0].upper().startswith(nama)).lower()
        if isi and "budi" not in kata(isi): gagal.append(f"Budi tidak disebut di {nama}")
    lain = [k for k, b in enumerate(blok, 1) if b[0].upper().startswith("IDE") and b[1] != "BUDI" and "budi" in kata(b[3].lower())]
    if lain: ingat.append(f"Budi juga disebut di blok {lain}, cukup 3 kemunculan")
    for k, b in enumerate(blok, 1):
        d = len(kata(b[3])) / TEMPO
        if b[2] is None: gagal.append(f"blok {k} ({b[0]}): narasi tanpa [V: ...]")
        elif d > 8: ingat.append(f"blok {k} ({b[0]}): {d:.0f} detik satu gambar, pecah jadi beberapa")
    for x in ingat: print("INGAT:", x)
    for x in gagal: print("GAGAL:", x)
    if not gagal: print("LOLOS")
    sys.exit(bool(gagal))
main()
