# HANDOFF v9 (session 9). Baca HANDOFF.md + v4..v8 dulu; ini = delta.
## Setup (cloud, terbukti ~1 menit): unzip handoff_v9.zip; git clone --depth 1 https://github.com/LilYoopug/pylearn-prototype repo ; mkdir fc; curl -sL -O https://github.com/storytold/figcraft/releases/download/v0.20.0/figcraft-0.20.0-linux-x86_64.tar.gz ; tar xzf ... -C fc ; `python3 run2.py bAll` (~3 dtk, 0 error). refs/ sudah ada di zip.
## Selesai sesi ini: 03 + 04 (v2/b03_04.py, sudah di BATCHES bAll). Dibandingkan: match/minor, tidak perlu fix.
- Pola: F(w390,h) top-level, tiap unit = F posisi absolut (generator tile 62px, gx58, gy54, kolom x=44/164/284; garis 4px dibuat dulu di bawah tile; tip MULAI w60 / LOMPAT KE SINI? w121 di-center; unit k>=2 diawali sbreak 47.6px; unit stride 444 (unit1) / 491.6; footnav("home") y=776 paling atas).
- 04: tile cur ditekan = y+5 tanpa shadow, popover x44 y261.6 w272 fill hue, shadow blur 26.
- Inset shadow (0 2px 0 #fff3 pada tile) tidak ada di CLI -> dilewati. Ikon banner/lock di ref sedikit lebih besar (opsional: modicon s=36, lock_icon 26).
## TODO (urutan): 08 & 33 (MateriReaderPage.tsx 280 baris + materiData.ts; tinggi 1669; css .mat-reader-*/.mat-hero/.mat-sec/.mat-ref-*/.mat-pitfall di index.css l.309-334; 08=current, 33=done). Setelah itu semua 35 frame terbangun.
## Lalu final: copy v2/out.figcraft -> pylearn_screens.figcraft, render pylearn_screens_page.png (--scale 1 --no-system-fonts), LAYOUT.md (id,x,y dari `info --json`), REPORT.md baris 01-35 (rapikan, saat ini append-only), `info --json` (1 page / 35 frame), pesan akhir Indonesian (berapa match/diff/UNSUPPORTED, font DIN->Roboto/Liberation Mono).
## Belum dilihat: 11,12,19,20,23,26,28,31,34,35 (+06 setelah fix, +05 setelah fix lh 120%).
## Hemat token: jangan jalankan app; lihat gambar hanya untuk compare (cmp.py NN,idx,<HEIGHTS>; idx = no-1).
