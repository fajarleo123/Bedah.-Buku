#!/usr/bin/env python3
"""Susun gambar + suara per shot jadi MP4 1920x1080 dengan gerak pelan dan subtitle. Butuh ffmpeg."""
import argparse, json, pathlib, subprocess, sys, tempfile

W, H, FPS = 1920, 1080, 30
FONT = "Poppins"
KLIP = {".mp4", ".mov", ".webm", ".mkv"}

def jalan(*a):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True)
    if r.returncode: sys.exit(f"ffmpeg gagal:\n{r.stderr[-1500:]}")
    return r.stdout

def lama(f):
    return float(jalan("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f))

def gerak(jenis, n):
    p = f"(on/{max(n - 1, 1)})"
    tengah = "x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2'"
    pilihan = {
        "masuk": f"z='1+0.10*{p}':{tengah}",
        "keluar": f"z='1.10-0.10*{p}':{tengah}",
        "kanan": f"z=1.10:x='(iw-iw/zoom)*{p}':y='(ih-ih/zoom)/2'",
        "kiri": f"z=1.10:x='(iw-iw/zoom)*(1-{p})':y='(ih-ih/zoom)/2'",
        "diam": f"z=1:{tengah}",
    }
    if jenis not in pilihan: sys.exit(f"gerak tidak dikenal: {jenis}. Pilihan: {', '.join(pilihan)}")
    return pilihan[jenis]

def jam(t):
    cs = round(t * 100)
    return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("hasil")
    ap.add_argument("--sampai", type=float, help="render hanya N detik pertama")
    ap.add_argument("--tanpa-subtitle", action="store_true")
    a = ap.parse_args()
    src = pathlib.Path(a.shots).resolve(); akar = src.parent
    data = json.loads(src.read_text(encoding="utf-8")); shots = data["shots"]
    for i, s in enumerate(shots, 1):
        for k in ("gambar", "audio"):
            if s.get(k) and not (akar / s[k]).is_file(): sys.exit(f"shot {i}: berkas tidak ada: {s[k]}")
        if not s.get("gambar"): sys.exit(f"shot {i}: gambar belum diisi")
        if not s.get("audio") and not s.get("durasi"): sys.exit(f"shot {i}: isi audio atau durasi")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp); t = diam = 0.0; daftar, dialog = [], []
        for i, s in enumerate(shots):
            if a.sampai and t >= a.sampai: break
            # jeda kecil setelah suara supaya kalimat tidak bertabrakan
            d = max(lama(akar / s["audio"]) + .15 if s.get("audio") else 0, s.get("durasi", 0))
            n = max(round(d * FPS), 1); d = n / FPS
            klip = pathlib.Path(s["gambar"]).suffix.lower() in KLIP
            diam += 0 if klip else d
            # klip lebih pendek dari suara: frame terakhir ditahan
            v = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                 f"tpad=stop_mode=clone:stop_duration={d},setsar=1,format=yuv420p[v];" if klip else
                 f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                 f"zoompan={gerak(s.get('gerak', 'masuk'), n)}:d={n}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p[v];") + (
                 f"[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d}[a]")
            suara = ["-i", akar / s["audio"]] if s.get("audio") else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            keluar = tmp / f"{i:04}.mkv"
            jalan("ffmpeg", "-y", "-i", akar / s["gambar"], *suara, "-filter_complex", v, "-map", "[v]", "-map", "[a]",
                  "-frames:v", n, "-c:v", "libx264", "-preset", "veryfast", "-crf", 16, "-c:a", "pcm_s16le", keluar)
            daftar.append(f"file '{keluar}'")
            if s.get("teks"):
                teks = s["teks"].replace("\n", " ").replace("{", "(").replace("}", ")")
                dialog.append(f"Dialogue: 0,{jam(t)},{jam(t + d)},Sub,,0,0,0,,{teks}")
            t += d
            print(f"shot {i + 1}/{len(shots)}  {d:.1f} dtk", flush=True)
        (tmp / "list.txt").write_text("\n".join(daftar))
        (tmp / "sub.ass").write_text(
            f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n"
            f"Style: Sub,{FONT},54,&H00FFFFFF,&H00201820,&H00000000,-1,1,4,0,2,240,240,64\n\n[Events]\n"
            "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + "\n".join(dialog) + "\n", encoding="utf-8")
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", tmp / "list.txt"]
        loud = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
        if data.get("musik"):
            cmd += ["-stream_loop", "-1", "-i", akar / data["musik"]]
            af = (f"[0:a]asplit[n][k];[1:a]aresample=48000,volume=0.25[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:release=400[md];"
                  f"[n][md]amix=inputs=2:duration=first:normalize=0,{loud}[a]")
        else: af = f"[0:a]{loud}[a]"
        vf = "[0:v]null[v]" if a.tanpa_subtitle else f"[0:v]subtitles={tmp / 'sub.ass'}[v]"
        jalan(*cmd, "-filter_complex", f"{vf};{af}", "-map", "[v]", "-map", "[a]", "-t", min(t, a.sampai or t),
              "-c:v", "libx264", "-preset", "medium", "-crf", 19, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.hasil)
    if diam / t > .4: print(f"INGAT: {diam / t:.0%} durasi berupa gambar diam, target maksimal 40%. Risiko dianggap slideshow.")
    print(f"Selesai: {a.hasil}, {lama(a.hasil):.1f} detik")
main()
