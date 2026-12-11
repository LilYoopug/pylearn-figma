# HANDOFF v6 (session 6). Baca HANDOFF.md + HANDOFF_v4.md + HANDOFF_v5.md dulu; ini = delta.
## Setup (cloud): git clone --depth 1 https://github.com/LilYoopug/pylearn-prototype repo ; CLI: mkdir fc; curl -sL -O https://github.com/storytold/figcraft/releases/download/v0.20.0/figcraft-0.20.0-linux-x86_64.tar.gz (+SHA256SUMS.txt; sha256sum -c --ignore-missing), tar xzf -C fc. Jalankan dari folder ini: `python3 run2.py bAll` (build ulang penuh, 0 error terakhir dicek).
## Selesai sesi ini (v2/b22.py, wired di bAll): 22, 23, 30, 31, 32 (studio u1l5). Total built: 25/35.
- Dibandingkan visual: 22 (match/minor), 30 (match/minor setelah fix), 32 (minor); 23 & 31 memakai builder yang sama, belum dilihat terpisah.
- Helper baru di b22.py: lock_icon, check_c, book_icon, studio_head(p), tabs(on), card, pips, helpcard, solpre, materi(name,H,wrong), kode(name,H,err).
- editor() di b09_13_20.py kini punya param errline (baris error: gutter merah + highlight). Komentar belum italic (tx() mengabaikan italic).
- csnip bar sekarang lh 150% (b24). Teks mono error: pakai ls "-12%" karena mono ref lebih sempit dari Liberation Mono.
## TODO berikutnya (urutan): 06 (SettingsPage.tsx; bAll sudah siap memuat b06_07 jika ada), 03/04/05/07/08/33 (LearnPage.tsx, MateriPage.tsx, MateriReaderPage.tsx, materiData.ts; css .tile/.unitbanner/.mat-* ada di HANDOFF.md). Lalu final: copy v2/out.figcraft -> pylearn_screens.figcraft, render pylearn_screens_page.png, LAYOUT.md, REPORT.md baris 01-35, info --json (1 page/35 frame), pesan akhir Indonesian.
## Belum dicek ulang setelah fix terakhir: 19, 20 (lihat v5), 11,12,26,28,34,35 (belum pernah dilihat).
## Aturan hemat token: jangan jalankan app; jangan lihat gambar kecuali untuk compare; satu batch = satu file bXX.py; cmp.py NN,idx,<HEIGHTS> (HEIGHTS dari bAll.HEIGHTS).
