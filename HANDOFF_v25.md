# HANDOFF v25 (baca HANDOFF_v24; ini delta). Semua langkah 0 px vs v22_base.png.
- BADGE/tile-tip: varian = WARNA unit (bukan kembar; merge -> 16k px salah, dibatalkan). Nama: Color=green/blue/teal/pink/orange/indigo/purple.
- BAR/lhead: Type=Classic|Exam|Studio|Onboarding|Intro, Progress=NN% (Usage=Base -> "Type=Onboarding, Progress=-", sebenarnya bar-only).
- Properti teks (work/v26.py): LabEditor t-com, ArrangeLine hint, TermCard ic/p/err. Layer berulang per varian (ln) & teks runs (baris kode berwarna) TIDAK di-bind (bind menyamakan isi/menghapus warna).
- COMPONENTS.md diregenerasi (work/docs.py IN OUT.md).
## Keputusan
- Peleburan lhead jadi boolean TIDAK dilakukan: varian beda isi progress + warna + bentuk hearts (instance vs frame) -> risiko tinggi 1:1. Sumbu Type/Progress sudah membuatnya mudah dipilih.
- 21 set lain tetap Usage=<nama layar> (deskriptif). Bisa dinamai semantik manual per set kalau perlu.
## Belum (opsional)
1. Nama semantik 21 set Usage=*.  2. Light mode (ditunda, pakai variabel saat prototype).
