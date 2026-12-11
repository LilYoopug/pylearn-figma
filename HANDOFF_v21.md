# HANDOFF v21 (baca HANDOFF_v20/v19; ini delta)
## Hasil: pylearn_screens_instances_v21.figcraft
- Poin 1 v19 SELESAI: 11 frame mentah (wide go, lab-mk-tab[ on], mat-foot-btn pri/sec/sec disabled) di dalam main
  diganti nested instance dgn PEMETAAN EKSPLISIT ke varian (struktur-sig memilih varian salah). work/v21.py IN OUT.
  Komponen tanpa instance kini: BUTTON/chipreset, CARD/mat-pitfall, CODE/TermCard, INPUT/Editor, INPUT/Slot (cek ulang).
- FONT ASLI DIPASANG: fonts/*.ttf -> salin ke ~/.fonts lalu `fc-cache -f` SEBELUM render (render TANPA --no-system-fonts).
  dinnr-*.ttf = DIN dari repo src/assets/fonts didaftarkan dgn nama keluarga "DINNextRoundedLTW04-Bold" (nama di file);
  JetBrains Mono 2.304 dari github JetBrains.
- Teks per-baris (1 node = 1 baris browser): 619 node satu-baris +3px lebar agar tidak terpecah (work/fontfix.py).
- BASELINE BARU: v21_base.png (render v21 dgn font asli). v14_base lama tidak valid lagi: ia punya layout basi
  (paragraf saling tumpuk di layar Lab/Materi) yg terhitung ulang begitu main diubah.
  tools/chk.sh: ganti /tmp/base.png dgn v21_base.png.
## Belum
1. Cek visual 35 layar v21 vs refs/ (screenshot app asli) - kini bisa karena font sama.
2. 5 komponen tanpa instance: nest atau hapus (cek orphaned).
3. Mode Light belum dicek.  4. Expose nested instance.  5. Konsolidasi lhead/bar/chip (boolean+hug), nama varian WxH.
