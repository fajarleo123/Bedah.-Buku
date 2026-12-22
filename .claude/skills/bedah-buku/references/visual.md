# Visual

Format 1920x1080, 30 fps.

## Gaya: 2D sederhana (disetujui pengguna, 23 Desember 2026)

Dipilih karena ringan dirender dan mudah dipakai ulang.

- Bentuk dasar, garis luar tebal, warna rata, tanpa tekstur rumit
- Tokoh digambar lewat kode sebagai bagian terpisah (kepala, mata, badan, tangan), supaya mukanya selalu sama dan bisa digerakkan
- Gerak cukup: kedip, angguk, angkat tangan, geser, zoom. Tidak perlu gerak bibir atau animasi jalan yang rumit
- Latar 3-6 bentuk besar. Gambar AI hanya untuk latar yang sulit digambar lewat kode, dan warnanya harus disamakan
- Jangan menawarkan 3D lagi kecuali pengguna memintanya

## Bukan slideshow

YouTube menyebut slideshow gambar sebagai contoh konten generik, jadi zoom pada gambar diam saja tidak cukup.

- Target: minimal 60% shot berupa klip dengan tokoh atau benda yang bergerak
- Gambar diam dengan zoom hanya untuk selingan: benda, angka, peta, teks
- Gerak harus punya arti: tangan menyerahkan uang, koin bertambah, tokoh menoleh. Bukan goyang terus-menerus
- Variasikan komposisi dan tempat antar-episode

`susun_video.py` menerima gambar maupun klip (mp4, mov, webm, mkv) di isian `gambar`, dan memberi peringatan kalau gambar diam lebih dari 40%.

## Ritme

- Menit pertama: ganti gambar tiap 2-4 detik
- Setelahnya: tiap 3-6 detik
- Satu gambar boleh jadi 2-3 shot: penuh, zoom ke muka, geser ke benda

## Aset yang dipakai ulang

Video 27 menit yang kami pelajari diperkirakan cukup dengan ±15 tokoh dan 10-12 tempat. Bangun stok, jangan membuat gambar baru untuk tiap kalimat.

- `aset/tokoh/`, `aset/latar/`, `aset/benda/`
- Catat tiap aset di `aset/daftar.md`: nama berkas, isi, dipakai di episode berapa
- Minimal sepertiga gambar tiap episode harus baru, terutama di menit pertama

## Tempat khas

**Warung kopi** adalah lokasi tetap untuk menjelaskan ide. Coretan penjelasannya ada di balik nota warung. Jangan pakai papan tulis dan tokoh berhoodie merah, karena itu ciri channel lain.

## Budi (usulan, belum disetujui)

Kepala bulat, mata titik, kaus kuning, badan sederhana.

## Mengubah ide jadi gambar

- Utang: dompet bocor
- Aset dan beban: dua ember, satu diisi keran, satu berlubang
- Bunga berbunga: tumpukan koin yang makin cepat tinggi
- Angka banyak orang: barisan ikon orang

## Teks

Tambahkan teks lewat kode, bukan lewat AI gambar, karena AI sering salah eja. Maksimal 5 kata di layar selain subtitle.
