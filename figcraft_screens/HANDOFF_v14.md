# HANDOFF v14 (baca ORIGINAL_TASK.md, HANDOFF_v12/v13.md, lalu COMPONENT_AUDIT.md)
Setup: setup.sh (CLI v0.20.0 sudah terbukti jalan; repo = clone dangkal; refs/ dari pylearn_screens_all.zip; /tmp/hs.txt utk diff.py).
## Selesai di sesi 14 (audit saja, file .figcraft TIDAK diubah)
- Temuan: 119 `component` flat, 0 variant set, 0 property, 0 instance; styles=0, variables=2.
- PoC (salinan) membuktikan: rename `Prop=Value` -> component.combineVariants -> component.addProperty(text, layer) -> instance.create -> instance.setProperties.
- Peringatan: varian beda ukuran membuat instance melar (primary 154 vs disabled 350). Seragamkan dulu.
## Berikutnya
1. Variable tokens dari src/index.css :root.
2. Bangun set per keluarga sesuai tabel COMPONENT_AUDIT.md bag.3 (mulai Tile, MatTopic, Button, Option/Chip, Footer, Progress, Hearts).
3. Ganti node layar jadi instance per keluarga, jalankan diff.py, bandingkan dengan REPORT.md (jangan naik >0.3).
4. Perbarui overrides.json (indeks anak berubah), re-export, update COMPONENTS.md.
Satu proses penulis .figcraft sekali jalan; --in/--out/--in-place; render --scale 1.
## Update 14b — Components page dibangun ulang
build_sets.py save (dari file asli) -> grid.py -> layout.py (urut; lib.py helper). 22 variant set + sisa komponen lepas; halaman Screens tidak diubah. Render: render F --page Components. Catatan: edit.duplicate pada komponen menghasilkan INSTANCE -> harus component.detach lalu component.create. Instance di layar BELUM dipasang. Teks komponen masih lorem.
