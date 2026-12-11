# HANDOFF v57 (delta dari v55)
File: pylearn_screens_instances_v57.figcraft
Sumber kebenaran: repo src/store/store.ts (ACCENTS, applyAppearance), src/index.css (:root dan light).

## Apa yang diubah aksen di repo (applyAppearance)
Hanya tiga variabel CSS yang berganti: --accent (hex), --accent-d (dark), --accent-soft (tint di dark, tintLight di light).
--blue, --blue-d, --tok-kw, dan warna semantik (green, red, gold, orange, pink) TIDAK ikut berganti.
Pemakaian --accent: tombol primary, navbar aktif, pilihan terpilih (.opt.on, .chip.on), fokus, tab lab, dll (35 pemakaian).
Pemakaian --blue: hanya --tok-kw (warna keyword kode).

## Perbaikan di v57
- blue dan blue-d di PyLearn Theme dikembalikan ke nilai tetap (#4bb0f6, #4099d6). Sebelumnya salah dialias ke aksen.
- accent-soft: Dark dan Light sekarang alias ke acc-soft-dark / acc-soft-light (tint dan tintLight dari repo), bukan opacity 15%.
- acc-d: nilai dark dari repo untuk semua 10 aksen.
- Nama mode disamakan dengan repo: Biru, Nila, Ungu, Merah Muda, Mawar, Merah, Oranye, Kuning, Hijau, Toska.
- Urutan swatch sama dengan ACCENTS repo (baris 1: Merah, Oranye, Kuning, Hijau, Toska; baris 2: Biru, Nila, Ungu, Merah Muda, Mawar).

## Status fitur swatch (belum selesai)
- Ganti warna aksen saat diklik: sudah berfungsi (diverifikasi render Pink).
- Tanda terpilih (ceklis dan ring) masih statis di Biru. Sudah dibuat variabel sel-1..10 dan ring-1..10, tapi belum diikat ke instance.
  Komponen Off (3296/3297) sudah diberi ceklis dan outline yang diwariskan ke instance, dan sudah dibersihkan (tanpa fill/stroke).
  Langkah berikutnya: override stroke tiap swatch ke sel-k, stroke ceklis ke sel-k, dan stroke outline ke ring-k, lalu isi outline untuk tombol on yang sudah ada (12190 -> ring-1).
- Ceklis dan ring di tombol on yang sudah ada (12192/12193, 12190) juga belum diikat.

## Lainnya yang sudah tersambung (lihat versi sebelumnya)
Kuis, classic, studi kasus, materi, navbar, studio, dialog keluar, chip tema (Dark/Light via variabel chip-a/b), tombol MULAI KUIS.
Belum: JALANKAN (23), SEBELUMNYA (08, 33), frame 20 tanpa header, frame 34/35 tanpa jalur masuk.
Verifikasi GPG figcraft belum dilakukan.
