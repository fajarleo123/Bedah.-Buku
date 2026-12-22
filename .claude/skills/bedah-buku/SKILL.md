---
name: bedah-buku
description: Membuat video YouTube bedah buku berbahasa Indonesia tanpa tampil wajah (faceless), 16:9, 20-25 menit, dengan narator, kisah dari buku, dan Budi sebagai tokoh pendamping. Pakai skill ini setiap kali pengguna minta naskah, hook, judul, deskripsi, thumbnail, daftar gambar, riset buku, atau render video untuk channel bedah buku, menyebut Budi, "episode berikutnya", "bedah buku", "ringkasan buku", atau judul buku yang mau dijadikan video, walau tidak menyebut kata skill. Mencakup juga seri kisah ulama dan kitab, yang aturannya berbeda (tanpa Budi, tanpa musik).
---

# Bedah Buku

Video dibangun dari **kisah di dalam buku**. Narator bercerita, penonton penasaran, lalu ide bukunya muncul sebagai jawaban. Bicara ke pengguna dalam bahasa Indonesia yang santai.

## Siapa yang diceritakan

Tokoh utamanya **berganti tiap ide**: penulis bukunya, orang nyata, atau percobaan yang diceritakan di buku. Jangan jadikan video ini biografi penulis. Kisah penulis dipakai kalau memang dramatis, biasanya di hook atau satu ide.

## Peran Budi

Budi karyawan bergaji UMR yang muncul **3 kali per video** (disetujui pengguna):

1. Hook: satu kalimat, Budi penasaran
2. Tengah: Budi mencoba satu ide. Hasilnya **berbeda tiap episode**: berhasil, gagal, menolak, atau berubah pikiran
3. Penutup: Budi memilih mana yang dipakai

Selebihnya murni kisah dari buku. Bagian "Tapi tunggu dulu" tetap ada di tiap ide dan dibawakan narator, karena itu pembeda channel ini. Setelah 2-3 video, cek grafik retensi: kalau penonton pergi saat Budi muncul, usulkan menghapusnya.

## Alur kerja

Kerjakan berurutan. Berhenti di tanda **[SETUJU]** sampai pengguna menyetujui, karena mengubah naskah jauh lebih murah daripada mengubah gambar dan suara.

1. **Pilih buku.** Lihat `rencana-konten.md` di akar repo. Buat folder `episode/NN-judul/`.
2. **Riset.** Kumpulkan 8-12 kisah dari buku, plus kritik terhadap bukunya. Catat sumber tiap fakta di `fakta.md`. Baca `references/riset-dan-aman.md`.
3. **Naskah.** Salin `templates/naskah.md`, baca `references/naskah.md`, lalu periksa:
   `python3 .claude/skills/bedah-buku/scripts/cek_naskah.py episode/NN-judul/naskah.md`
   Perbaiki sampai tidak ada GAGAL. **[SETUJU]**
4. **Judul, thumbnail, deskripsi.** Baca `references/kemasan.md`. Beri 3 pilihan judul. **[SETUJU]**
5. **Suara.** Buat satu berkas audio per blok `[V: ...]`, supaya durasi gambar otomatis mengikuti narasi. Sebutkan biaya sebelum memakai layanan berbayar. **[SETUJU]**
6. **Gambar dan gerak.** Baca `references/visual.md`. Video tidak boleh berupa slideshow gambar diam. Pakai ulang aset di `aset/` dulu, baru buat yang kurang. Tunjukkan 3-5 contoh sebelum membuat semuanya. **[SETUJU]**
7. **Susun video.** Isi `shots.json` (contoh di `templates/shots.json`), lalu:
   `python3 .claude/skills/bedah-buku/scripts/susun_video.py episode/NN-judul/shots.json hasil.mp4`
   Uji 60 detik pertama dulu dengan `--sampai 60`.
8. **Periksa akhir.** Tonton cuplikan awal, tengah, akhir. Cek ejaan subtitle, gambar yang tidak nyambung, volume, dan fakta. Baru serahkan.

Jangan mengunggah atau menerbitkan ke YouTube tanpa perintah jelas dari pengguna.

## Seri Islam

Untuk kisah ulama atau kitab, baca `references/seri-islam.md` sebelum mulai. Aturan visual, musik, dan pengecekannya berbeda, dan Budi tidak dipakai.

## Yang belum dikunci

Gaya gambar sudah diputuskan: **2D sederhana** (lihat `references/visual.md`). Desain Budi, suara narator, dan nama channel belum diputuskan. Tanyakan saat dibutuhkan, lalu perbarui bagian ini dan `references/visual.md`. Jangan mengarang seolah sudah disetujui.
