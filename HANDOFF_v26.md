# HANDOFF v26 (baca HANDOFF_v25 dulu; ini delta). Fokus: state "jawaban TERPILIH" quiz/exam, semua dari komponen.
## Setup
bash setup.sh; cp fonts/*.ttf ~/.fonts; fc-cache -f. File kerja: pylearn_screens_instances_v27.figcraft. Helper: work/v27lib.py (dup, setp, finds, foot_of; F=/tmp/v27.figcraft -> salin file ke sana dulu).
## Selesai (baris baru y=12200, x=0/470/940/1410)
- BAR/Footer: varian baru Verdict=Ready (tombol PERIKSA aktif, fill #4BB0F6 + shadow #4099D6). Dipakai semua state terpilih.
- INPUT/Slot Filled: kini punya teks (prop t1), lebar tetap 46.24 (di app melebar; shift teks kode belum dibuat).
- 36 Classic choice selected: dup 2107, CHOICE/Choice State=Selected opsi 1, Footer Ready. 0 hack, cocok.
- 37 Classic cloze selected: Slot Filled t1=print di kode + chip bank "print" = Chip Selected (instance.swap ke 4205, sizingH hug).
- 38 Exam quiz 2 cloze selected: Slot Filled "int" + chip "int" Selected + Footer Ready.
- 39 Exam quiz 1 choice selected: opsi 1 Selected + Footer Ready.
## Teknik penting
- edit.duplicate {ids,map:true} -> instance tetap instance. Nested instance di dalam instance: cari id via load() lalu finds(pred); slot Exam: source==12380 (main 4994), slot Classic: kind.component in (3328,4269).
- Varian "Usage=*" di CHOICE/Choice TIDAK punya prop State -> setProperties diam-diam gagal; pakai instance.swap ke 4205 (Chip Selected) / 4195 (Option Selected) lalu sizingH hug.
- Jangan jalankan satu skrip yang dup+swap dalam 1 run: dup dikomit lebih dulu; kalau skrip berikutnya gagal, frame sisa tetap ada (cek/hapus duplikat).
## BELUM (urut prioritas)
1. Arrange terpilih (Classic 18 & Exam 12): INPUT/arrange adalah komponen monolit (.line=ArrangeLine v2 + bank berisi chip). Buat ArrangeLine varian "Picked" (chip Chip Default di dalam line, tanpa hint) lalu bank dikurangi token terpilih (contoh Classic: line "print" "(" ; bank ")" "42" "echo"; Exam: line "true"/"=" dst).
2. Code answer (Classic 19): LabEditor varian baru berisi kode berwarna (print("Hello, Py!")) + Footer Ready (Usage=Classic study runnable sudah btn blue; pakai Ready). Studio code tab (23) dengan kode terketik; Exam case study (13) kode terketik.
3. Onboarding 01 (nama terisi: INPUT/TextInput Focus/filled + Button aktif), 02 (tier Selected sudah ada? cek), Settings 06 (nama diubah -> SIMPAN aktif).
4. Handoff berikut: versi BENAR & SALAH (Choice Right/Wrong, line Right/Wrong, Footer Good/Bad, Slot, Res, rev-card) untuk setiap jenis; juga Exam 25/29 sudah ada salah -> cek 1:1 dengan komponen.
5. Cek 1:1 komponen vs frame polos: bandingkan render frame ber-instance vs ref (python3 tools/refcmp.py) tiap frame baru; slot Filled lebih kecil dari font kode (perbaiki fontSize/ shift).
## Konteks ringkas (dari v21-v25, tetap berlaku)
- Tujuan: 35 layar PyLearn 1:1 sebagai instance komponen (ORIGINAL_TASK.md, SCREENS.md di refs/). Baseline render v22_base.png; cek 0 px: python3 px.py v22_base.png out.png ; vs app: tools/refcmp.py.
- Font: DIN + JetBrains Mono di fonts/ -> ~/.fonts, fc-cache -f; render TANPA --no-system-fonts.
- Pipeline lama: work/*.py (v17-v26, fontfix2, docs.py regenerasi COMPONENTS.md). CLI: CLI_NOTES.md (figcraft_screens/). Jalankan setup.sh untuk unduh CLI + clone repo.
- Catatan: v22_base.png TIDAK mencakup baris baru (y>=12200); baseline 35 layar lama tetap 0 px, frame 36-39 baru belum punya baseline.
- Frame lama 10/11/12/16/17/18/19 tetap state "belum menjawab"; 36-39 = versi terpilih.
