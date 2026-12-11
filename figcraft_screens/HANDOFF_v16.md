# HANDOFF v16 (baca ORIGINAL_TASK.md, HANDOFF_v12-v15.md dulu; ini delta)
## Hasil sesi 16
pylearn_screens_instances_v16.figcraft: 413 node layar (naik dari 354) diganti INSTANCE; diff semua 35 layar IDENTIK dgn baseline (sum mean 93.2 = baseline, tak ada yg naik).
Sisa frame keluarga-komponen yg belum instance: 9 (2 widget mat-sec + 2 mat-pitfall = teks `runs`; Check/Close/Alert/bar ada di dalam kontainer runs).
Pendekatan: work/build3.py = build2 + langkah 1b: frame layar terluar yg namanya keluarga komponen tapi signature tak cocok -> edit.duplicate -> node.reparent ke kontainer komponen -> component.create -> jadi VARIAN (84 varian baru; set existing: reparent ke set dgn nama prop yg sama "State=<WxH>"; komponen lepas: rename "Size=Base" + combineVariants, lalu set dinamai ulang). Teks t1..tn lalu dibind seperti biasa. Varian = persis frame layar -> pasti 1:1.
Layout: semua set yg disentuh disusun ulang (grid varian) & ditumpuk di area baru di BAWAH halaman Components (x=40). Plat "preview bg" lama di section atas kini kosong (set pindah) -> rapikan.
Run: cd work; python3 build3.py OUT (dari /tmp/base.figcraft = v14_base); lalu bash work/chk.sh OUT. env.sh harus ada di folder induk dari realpath handoff (scratchpad/env.sh) dan work/env.sh. work/un.py, work/grp.py = analisis frame belum cocok.
## Catatan kualitas (belum sempurna sbg design system)
- Banyak varian = bentuk persis layar (mis. lhead 14 varian, bar 13 varian lebar-fill, chip/tile-tip lebar teks). Idealnya: lhead -> 1 komponen + boolean (timer/snd/hearts) + instanceSwap ikon (.x Close/Arrow); bar -> override lebar fill; chip/tag-pill -> hug.
- Ikon belum nested instance/instanceSwap. Varian dinamai "WxH" (+ "v2","v3" bila ukuran sama tapi struktur beda) -> beri nama bermakna.
- Frame ber-`runs` (mat-sec, mat-pitfall) belum instance (properti teks meratakan gaya) -> buat varian tanpa bind teks.
## Berikutnya
1 konsolidasi varian (lhead/bar/chip) dgn boolean+hug, validasi chk.sh tiap langkah; 2 ikon nested + instanceSwap; 3 runs; 4 rapikan Components page (hapus plat kosong, beri label set), update COMPONENTS.md; 5 HANDOFF_v17.
