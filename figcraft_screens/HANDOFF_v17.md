# HANDOFF v17 (baca ORIGINAL_TASK.md, HANDOFF_v15/v16.md; ini delta)
## Hasil sesi 17: pylearn_screens_instances_v17.figcraft
- Verifikasi v16 vs v14_base: 0 piksel beda.
- v17 vs v14_base (35 layar, ambang >8/255): 93 piksel antialias tunggal di layar 20 & 24; 33 layar lain 0.
- Instance di halaman Screens: 413 (v16) -> 875 (hitungan termasuk nested); 0 orphan di kedua halaman.
- Ikon = komponen seukuran asli (set ICON/<nama>, varian per ukuran/warna), nested di komponen induk + properti instanceSwap per ikon sumber. Wrapper ICON lama 32x32 dihapus, KECUALI ICON/Trophy (dipakai layar).
- Baru: PATH NODE/Connector (126x), CARD/MatPitfall, CARD/MatSection (runs, tanpa bind teks), CARD/MatTopicOpen, INPUT/LabEditor, INPUT/ArrangeLine, CODE/TermCard.
- Halaman Components: 10 kolom per kategori + label, latar gelap, plat kosong dihapus.
## Cara ulang
work/v17.py IN(v16) OUT -> work/tidy.py OUT -> bandingkan piksel (px.py, chk.sh di folder tools/). env.sh (export BIN=...) ada di handoff/ dan induknya.
## Pelajaran (penting)
- Node instance di JSON tak punya 'type'; 'kind' berupa dict; isi layer mirror tidak tersimpan (baca dgn node.get).
- Satu properti instanceSwap = satu default: bind hanya layer yg sumber ikonnya sama.
- Mengganti layer DI DALAM main komponen menghapus override teks instance di layar -> pulihkan (langkah 4 v17.py).
- component.create atas rectangle membuat wrapper clip:true -> set clip:false.
- Sebelum hapus komponen, cek node.find {orphaned:true} sesudahnya.
## Belum
1. Konsolidasi varian bentuk-layar (lhead 14, bar 13, chip/tile-tip) -> boolean + hug; ganti nama varian "WxH"/angka jadi bermakna.
2. Color styles / variables dari src/index.css :root (file saat ini 0 styles, 0 variables).
3. Properti teks untuk set baru yg multi-varian (LabEditor, ArrangeLine, TermCard); boolean property.
4. Node mentah tersisa umumnya kontainer layout (body, options, bank, unit N); cek 'res' (4) apakah perlu komponen.
5. Update COMPONENTS.md (masih daftar per layar nama lama; nama set baru ada di atas).
Validasi tiap langkah: piksel diff vs v14_base harus tetap (<=93).
