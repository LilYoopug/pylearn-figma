# HANDOFF v13. Baca ORIGINAL_TASK.md + HANDOFF_v12.md (setup sama); ini delta.
Setup tambahan: diff.py butuh /tmp/hs.txt:
python3 -c "import glob;from PIL import Image;open('/tmp/hs.txt','w').write(','.join(str(Image.open(glob.glob(f'refs/{i:02d}_*.png')[0]).size[1]) for i in range(1,36)))"
JANGAN pipe run2.py ke head.
Selesai: fix geometri 08,13,20(foot),21,22,30,31,32,33. Hasil: 13 match, 18 minor, 4 diff (13=6.76, 20=7.00, 22=6.60, 24=6.35). Deliverable sudah diexport.
Sisa opsional: 20 y300-500 ~3px; 13/22/24 geser kecil.
Gagal: bold mono via fontStyle/fontWeight (create maupun text.style) tidak mengubah render.
## Update sesi 13b
20 diperbaiki (5.48). Sisa diff: 13, 22, 24 (~6.4-6.8), perlu fix per elemen, bukan pad global (percobaan di 24 memperburuk). Faux-bold via stroke juga tidak membantu.
## Update 13c
tune.py <nomor layar...> = penyetel spacing otomatis (jalankan run2.py dulu); hasil di overrides.json, diterapkan run2.py. Overrides berbasis indeks anak: hapus overrides.json layar terkait bila struktur builder diubah.
## Update 13d
Page "Components" (119 komponen, layout per section) dibuat oleh components.py (butuh comp_list.py). Setelah run2.py bAll, jalankan lagi python3 components.py. Instance di layar belum ditautkan ke komponen.
- Components: teks variabel jadi lorem (lorem.py, daftar FIXED), section terang + alas gelap "preview bg".
- ICON: semua frame 32x32, glyph 28px (components.py).
