# HANDOFF v12 (sesi 12). Baca ORIGINAL_TASK.md + HANDOFF_v11.md; ini = delta.
## Setup (cloud, ~1 menit)
unzip handoff_v12.zip -d h && cd h; git clone --depth 1 https://github.com/LilYoopug/pylearn-prototype repo; mkdir fc; curl -sL -O https://github.com/storytold/figcraft/releases/download/v0.20.0/figcraft-0.20.0-linux-x86_64.tar.gz; tar xzf figcraft-*.tar.gz -C fc
FONT WAJIB (font repo): mkdir -p ~/.fonts; cp figcraft_screens/fonts/*.ttf ~/.fonts; fc-cache -f   (DIN = family DINNextRoundedLTW04-Bold; JetBrains Mono Regular/Bold/BoldItalic)
Build: `python3 run2.py bAll` (build + post.py + render TANPA --no-system-fonts; JANGAN pakai `| head` karena post.py print -> BrokenPipe).
## Alat bantu (hemat token)
diff.py = selisih piksel per layar (jalankan dulu); vc.py out.png N:y0:y1 [...] = crop ref|mine; shift.py N 100 = geser vertikal per band (+ = mine lebih rendah); seg.py N x = posisi segmen warna.
post.py = langkah pasca-build: "Perhatian:" oranye (node "pitfall text") + komentar italic (node "t-com"); otomatis dipanggil run2.py.
## Selesai sesi ini
Font DIN+JetBrains Mono aktif; hapus ls negatif Roboto (fl.py tx). Fix: 05 (lh/wrap), 08/33 (pill, head sandbox h=54), 13 (spasi editor/meta), 20 (label rev-row lh 120%), 22/31/32 (help section), 24 (snippet lh px 24.06, term head), 25/29 (foot bad: spaceBetween, ans putih, pad 20), 30 (editor wrap hanya state err).
## Diff terakhir (mean): 05 3.8 | 08 8.4 | 13 10.7 | 20 8.1 | 22 6.8 | 24 6.4 | 25 5.7 | 30 7.2 | 31 7.2 | 32 7.8 | 33 8.5 | lainnya <6
## TODO berikutnya
20 bagian bawah (y>=1000 geser ~-7), 13 (geser -3/-4 di y100-400), 08/33 (+2..+5 kumulatif), 22-24 sisa, 19 & 21 belum disentuh, lalu export ulang (copy v2/out.figcraft -> figcraft_screens/pylearn_screens.figcraft, v2/page.png -> pylearn_screens_page.png, REPORT.md dari diff.py).
## Catatan
- Percobaan gagal: lh 160% pada desc 09/13 (memperburuk), +2px token editor global (merugikan 19/23/30), lh 125% pada val rev-row (terlalu pendek).
- `font:` shorthand CSS mereset line-height ke normal -> pakai lh 120% untuk elemen itu.
