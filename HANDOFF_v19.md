# HANDOFF v19 (baca HANDOFF_v17.md, v18.md; ini delta)
- pylearn_screens_instances_v19.figcraft: v18 + frame mentah di DALAM komponen induk diganti nested instance (work/v19.py IN(v18) OUT).
- Piksel vs v14_base (Dark): 93 (antialias layar 20 & 24). 0 orphan.
- Dikecualikan (override teks hilang saat di-nest): wide go, lab-mk-tab, mat-foot-btn*.
- Komponen tanpa instance: 33 -> 8: BUTTON/MatFootBtn,BUTTON/Tab,BUTTON/chipreset,BUTTON/widego,CARD/mat-pitfall,CODE/TermCard,INPUT/Editor,INPUT/Slot
## Belum
1. Nest 3 keluarga yg dikecualikan (pulihkan warna/gaya override, bukan hanya teks).
2. 8 komponen tak terpakai: nest atau hapus (cek orphaned).
3. Mode Light belum dicek.
4. Konsolidasi lhead/bar/chip (boolean + hug), nama varian "WxH".
5. Expose nested instance (component.exposeInstance) supaya properti anak muncul di induk; cek properti teks induk masih bekerja pada layer yg kini nested.
