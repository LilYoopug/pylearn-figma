# HANDOFF v15 (baca ORIGINAL_TASK.md, HANDOFF_v12/v13/v14.md dulu; ini delta)
Tujuan: komponen di halaman Components harus bisa menggantikan 1:1 node layar sebagai instance. Jika dipasang tampilannya kurang cocok -> perbaiki KOMPONEN sampai diff layar tidak naik (>0.3 dilarang).
## Setup
setup.sh (CLI v0.20.0), font di ~/.fonts (fc-cache -f), /tmp/hs.txt untuk diff.py, refs/ dari pylearn_screens_all.zip.
cp figcraft_screens/pylearn_screens_v14_base.figcraft /tmp/base.figcraft  # (lama: cp base_v14.figcraft)
cp base_v14.figcraft /tmp/base.figcraft ; env.sh.example -> ../env.sh di folder induk work/ (isi: export BIN=<path figcraft-cli>).
Baseline diff: baseline_diff.txt. Render layar: render F --page "PyLearn Screens" -o handoff/v2/page.png --scale 1 ; python3 diff.py. work/chk.sh F = render + tampilkan layar yg diff-nya berubah vs /tmp/base_diff.txt.
## Hasil sesi 15
pylearn_screens_instances_v15.figcraft = 354 node layar diganti instance, SEMUA layar diff sama dengan baseline (tidak ada yg naik).
Pipeline: work/build2.py OUT.figcraft (dari /tmp/base.figcraft): (1) varian warna Tile Jump (Teal/Pink/Orange/Indigo/Purple) via component.addVariant + node.set; (2) properti teks t1..tn di semua komponen (addProperty di varian bertext terbanyak, bindProperty field characters di varian lain); (3) cocokkan frame layar ke komponen lewat signature (gen.py: struktur, warna, ukuran; abaikan teks & nama/tipe root); (4) swap.py: instance.create(parent,x,y) -> setProperties (hanya teks yg beda dari default) -> sizing -> edit.delete lama -> node.reorder ke indeks asli. Batch 150.
Pelajaran: instance.create dgn ID set = varian default (Open, bukan Locked) -> pakai ID varian eksplisit. Frame berisi teks `runs` (mat-pitfall "Perhatian:") dikecualikan karena properti teks meratakan gaya. Node instance di JSON tak punya 'type' (punya 'kind'). Satu proses penulis; run harus --in/--out/--in-place.
## Belum cocok (~282 frame) -> perbaiki komponen
lhead 390x70 vs komp 52; bar/bar fill (lebar dinamis, komp 350); chip default 87 vs 63; tile-tip 121 vs 60; mat-tag-pill 112/91 vs 61; .hearts 45x28 vs 43x26; Heart 28 vs 32; lab-pips 114 vs 54; lab-filetab 84 vs 115; widget mat-sec 426 vs 339; lab-mk-panel 933 vs 767; lab-study-run 154 vs 34; lab-toolbar 350 vs 183; rev-card 183 vs 185; lab-mission 151 vs 150; mat-unit-head x6 (aksen per unit -> varian); footnav & navbtn (ikon beda per tombol -> varian Active Home/Materi/Settings atau instance-swap ikon); frame ikon (Close, .x, FastForward, ModuleIcon, Check, Trophy) ukuran layar != wrapper 32x32; code/code lines.
## Berikutnya
1 samakan ukuran/varian komponen di atas (jangan ubah layar), 2 ikon sebagai instance nested + instanceSwap, 3 jalankan build2 + chk.sh, 4 export ke figcraft_screens/, update COMPONENTS.md, tulis HANDOFF_v16.md. Hemat token.
## Isi zip gabungan (v13 + v14 + v15)
Semua file v13 asli tetap ada (HANDOFF*.md, run2.py, diff.py, tune.py, components.py, refs/, v2/, fc tarball asc, dll). Ditambah: HANDOFF_v14.md, HANDOFF_v15.md, work/ (build2/swap/gen/lib/chk.sh), baseline_diff.txt, env.sh.example.
figcraft_screens/pylearn_screens.figcraft = versi v14 (halaman Components 22 set, belum ada instance). figcraft_screens/pylearn_screens_instances_v15.figcraft = terbaru (354 instance). *_v14_base.figcraft = input build2.py.
Catatan: tulis ulang path env.sh (BIN) setelah setup.sh; work/ memakai ../env.sh dan handoff/v2/page.png milik diff.py.
