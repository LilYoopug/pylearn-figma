# HANDOFF v24 (baca HANDOFF_v21; ini delta). Fokus: komponen 1:1. Light mode DITUNDA (pakai variabel nanti saat prototype).
## Setup cepat
bash setup.sh; cp fonts/*.ttf ~/.fonts && fc-cache -f   (render TANPA --no-system-fonts)
Baseline: v22_base.png. Cek: python3 ../px.py v22_base.png out.png (harus 0) ; vs app asli: python3 tools/refcmp.py out.png ; visual: tools/side.py out.png 2,13 [y0:y1] -> /tmp/s.png
## Pipeline v21 -> v24 (semua 0 px vs v22_base kecuali fontfix2 yg MEMBENTUK baseline)
- work/fontfix2.py: teks satu-baris -> textAutoResize widthAndHeight (565 node), KECUALI teks berproperti lebar>=200 (slot paragraf, mis. tier sub).
  Selisih vs screenshot app per layar: rata2 ~7.4% -> ~2.9% (maks 7.1% layar 24; sisa = geser 1-3px).
- work/v23.py: slot x2 -> INPUT/Slot Empty; chip "Salin" x4 -> BUTTON/chip; hapus duplikat CODE/TermCard lama(4315), INPUT/Editor, CARD/mat-pitfall, BUTTON/chip reset. 0 orphan. SEMUA komponen kini punya instance.
- work/v24.py: 118 nested instance non-ikon di-expose (component.exposeInstance).
- work/v25.py: 82 varian "Size=WxH" -> "Usage=<nama layar>", Size=Base -> Usage=Base.
## Belum
1. Konsolidasi sejati lhead(14)/bar(13)/tile-tip(7): boolean props + hug agar varian Usage=* bisa dilebur. Wajib cek 0 px tiap langkah.
2. Properti teks set multi-varian (LabEditor, ArrangeLine, TermCard); regen COMPONENTS.md (work/docs.py).
3. Light mode (ditunda).
