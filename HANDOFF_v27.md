# HANDOFF v27 (baca HANDOFF_v26 + v25 dulu; ini delta). File kerja: pylearn_screens_instances_v28.figcraft. Preview: new_states_rows.png
## Setup
bash setup.sh; cp fonts/*.ttf ~/.fonts; fc-cache -f; cp pylearn_screens_instances_v28.figcraft /tmp/v27.figcraft  (v27lib.py memakai F=/tmp/v27.figcraft); source work/env.sh; cd work
## Peta frame baru (semua instance komponen; di bawah layar 01-35)
Baris y=12200: 36 Classic choice selected(x0) | 37 Classic cloze selected(470) | 38 Exam quiz 2 cloze selected(940) | 39 Exam quiz 1 choice selected(1410) | 40 Classic arrange selected(2350) | 41 Classic arrange right(2820)
Baris y=13300: 42 Classic arrange wrong(0) | 43 Exam quiz 4 arrange selected(470) | 44 ...right(940) | 45 ...wrong(1410) | 46 Classic code selected(2820)
(Hindari x=1880,y<12650: frame 33 setinggi 1669 menutupinya.)
## Komponen baru/diubah
- BAR/Footer: Verdict=Ready (PERIKSA aktif). Verdict=Good: judul hijau #58CC04, baris "fb ans" disembunyikan (Benar! saja). Teks via props t1 (judul), t2 (Jawaban:), t3. Bad: "Kurang tepat" + "Jawaban: ...".
- INPUT/Slot Filled: teks prop t1, lebar tetap 46.24 (app melebar).
- INPUT/ArrangeLine: varian Variant=Picked/Right/Wrong (garis atas-bawah: default/hijau #58CC04/merah #FF4C4B) + SLOT "chips"; chip dimasukkan lewat instance.slotInsert (component 3373 Chip Default) lalu setp t1 + sizingH hug.
- INPUT/LabEditor: Variant=Typed (print("Hello, Py!") berwarna: pink #F887D1, hijau #58CC04, putih).
- Classic arrange: instance monolit INPUT/arrange (5706) di-DETACH di frame 40-42 (line & chip bank tetap instance). Exam arrange tanpa detach. Opsional: buat varian monolit.
## Helper (work/v27lib.py)
dup(src,x,y,name), setp(id,props), finds(N,root,pred), foot_of(N,fr), build_arrange(src,name,x,y,variant,picked,bank,footer,detach_id) . Pola: tiap run CLI commit sendiri; kalau gagal di tengah, frame sisa tetap ada -> hapus manual. Varian Choice "Usage=*" tak punya State: pakai instance.swap (Chip Selected 4205, Option Selected 4195).
## BELUM
1. Right/Wrong untuk choice (Option Right 4197/Wrong 4199 + Footer Good/Bad; exam 25/29 sudah ada salah, cek 1:1), cloze (Chip Right/Wrong + slot), code (Classic code benar/salah: output terminal + Footer).
2. Selected lain: Studio code tab (23) kode terketik, Exam case study (13) kode terketik, Onboarding 01 nama terisi, Settings 06 diubah (SIMPAN aktif).
3. Cek 0px/1:1 frame 36-46 vs referensi (tools/refcmp.py); slot Filled font/ lebar; Verdict=Good tombol masih bernama 'btn danger' tapi berwarna biru (rename).
