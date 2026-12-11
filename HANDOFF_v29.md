# HANDOFF v29 (delta dari v28). File kerja: pylearn_screens_instances_v32.figcraft
Setup: sama v28 (unzip handoff_v28_full.zip -> h; bash setup.sh; fonts; echo 'export BIN=...' > env.sh di h/ DAN work/../; cp v31 ke /tmp/v27.figcraft; cd work). rf.py BARU: `python3 rf.py <frameId> out.png` render 1 frame saja (copy temp, hapus frame lain).
## Selesai v29 (baris y=16600)
- 55 Classic code right (id 13367, x0): dup frame 46 + LabEditor Variant=Typed + lab-term instance (3982, t2 "Hello, Py!"; header nested: node.set text ">_ Output", prop t1 tidak tembus) + Footer Good t1 "Benar!".
- 56 Classic code wrong (id 13415, x470): sama, terminal output "Hello" + Footer Bad t1 "Kurang tepat" t2 'Hasil: "Hello"' (teks panjang menabrak tombol LANJUT).
## BELUM
1. (SELESAI v29b) Frame 46 editor diset Variant=1, cocok ref 19. File kerja: v32.
2. Frame 55/56: editor Typed sama di kedua; salah idealnya kode berbeda / varian LabEditor baru. Footer Good di app juga punya span msg "Output sesuai!" (varian Good menyembunyikan t2) -> cek ref.
3. lab-term varian Error (border merah, teks merah) belum ada; saat ini hanya Base.
4. Selected lain: Studio code tab (23), Exam case study (13). Slot Filled sejajar (v28 #3). Cek 0px (refcmp). Regenerasi COMPONENTS.md.
## Status terakhir (akhir sesi)
- File kerja = v35. Frame 46 sudah Variant=1 (cocok ref 19).
- SELESAI: frame 56 kini memakai INPUT/LabEditor varian BARU Variant=TypedWrong (id 13485; print("Hello") dengan ")" digeser rapat) -> editor, terminal "Hello", footer Bad konsisten. Catatan: posisi anak instance tidak bisa dioverride (harus edit main / varian baru) -> pola: edit.duplicate varian main + node.set di main + setp Variant.
- SELESAI v34: Footer Good di frame classic benar (41 "Sintaks rapi!", 47/49 "Bagus!", 55 "Output sesuai!") kini menampilkan pesan: override visible=true pada layer "fb ans" (source 4217) + setp t2. Varian Good main tetap menyembunyikannya (exam hanya "Benar!", sesuai ModuleExamPage).
- Setup: lihat HANDOFF_v28.md (unzip -> h; bash setup.sh; fonts; env.sh berisi export BIN=...; cp v35 ke /tmp/v27.figcraft; cd work). rf.py = render 1 frame.
- Urutan baca: ORIGINAL_TASK.md, HANDOFF.md, v3..v28, lalu HANDOFF_v29.md.
- SELESAI v34b: COMPONENTS.md diregenerasi (python3 work/docs.py /tmp/v27.figcraft COMPONENTS.md; LabEditor 8 varian, Footer 34 instance).
- SELESAI v35: (a) CODE/TERMINAL/lab-term punya varian BARU Usage=Output (isi mono abu, id 13497) & Usage=Error (border+teks merah mono, id 13502); frame 55/56 sudah di-swap ke Output (isi sebelumnya sans = beda dgn app). Error belum dipakai frame (butuh editor kode salah-sintaks). (b) INPUT/LabEditor varian baru "Variant=4 Typed" (id 13507, solusi exam lines 5-6 berwarna) & "Variant=5 Typed" (id 13647, price = 9.5 / count = 4 emas). Frame BARU 57 Exam case study typed (id 13548, x940 y16600) & 58 Studio code tab typed (id 13672, x1410) = dup frame 13/23 + instance.swap editor bersarang (frame asli 13/23 TIDAK diubah). Catatan: map dup tidak memuat anak instance -> cari via walk (source==id di main).
- BELUM tersisa: slot Filled sejajar (2-3px, v28 #3); cek 0px frame 36-58 vs ref dasar 16/17/18/19/25/26/13/23 (refcmp hanya layar polos); pakai lab-term Error di frame baru (classic code syntax error) bila perlu.
