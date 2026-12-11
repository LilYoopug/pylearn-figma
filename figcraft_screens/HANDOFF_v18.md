# HANDOFF v18 (baca HANDOFF_v17.md dulu; ini delta)
## Hasil: pylearn_screens_instances_v18.figcraft
- Koleksi variabel "PyLearn Theme" (Dark, Light) dari src/index.css; 1448 paint di-bind.
- Teks putih di atas warna aksen (54) sengaja literal. Paint semi-transparan & teks runs TIDAK di-bind (bind menghapus opacity).
- 51 varian ikon dinamai "Size=NN, Color=token".
- COMPONENTS.md dibuat otomatis (work/docs.py).
- Piksel vs v14_base (mode Dark): 93 (antialias layar 20 & 24), sama dgn v17.
Run: work/v18.py IN(v17) OUT (butuh clone repo di /home/claude/w/repo).
## Belum
1. Mode Light BELUM dirender/dicek.
2. Komponen dgn 0 instance langsung menurut component.list (kolom instance di COMPONENTS.md): BADGE/.hearts,BADGE/Timer,BADGE/lab-filetab,BADGE/lab-pips,BADGE/mat-hero-badge,BAR/bar,BAR/lab-filebar,BAR/lab-mk-actions,BAR/lab-snippet-bar,BUTTON/.snd,BUTTON/.x,BUTTON/MatFootBtn,BUTTON/NavBtn,BUTTON/Swatch,BUTTON/Tab,BUTTON/ThemeChoice,BUTTON/back,BUTTON/btnrun,BUTTON/chip,BUTTON/chipreset,BUTTON/settings-save-btn,BUTTON/widego,BUTTON/wideout,CARD/HelpCard,CARD/ObjRow,CARD/lab-mission,CARD/mat-pitfall,CARD/rev-row,CODE/TERMINAL/lab-sol-pre,CODE/TermCard,INPUT/Editor,INPUT/Slot,INPUT/settings-name-row
   -> cek apakah induknya masih memakai frame mentah; nest instance di dalam main (pulihkan override teks, lihat v17.py langkah 4), atau hapus duplikat (cek orphaned).
3. Konsolidasi lhead/bar/chip dgn boolean + hug; nama varian "WxH" non-ikon.
4. Properti teks set multi-varian baru; bind paint semi-transparan via nilai {alpha:{variable,opacity}}.
