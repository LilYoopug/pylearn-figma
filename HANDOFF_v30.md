# HANDOFF v30 (delta dari v29). File kerja: pylearn_screens_instances_v39.figcraft
Setup: unzip -> h; CLI: download langsung https://github.com/storytold/figcraft/releases/download/v0.20.0/figcraft-0.20.0-linux-x86_64.tar.gz (API/redirect GitHub 403 di sandbox, URL langsung OK; cek sha256 vs SHA256SUMS.txt); echo 'export BIN=<path figcraft-cli>' > env.sh & work/env.sh; cp fonts/*.ttf ~/.fonts; fc-cache -f; git clone repo; cp v39 /tmp/v27.figcraft; cd work. rf.py = render 1 frame (python3 rf.py <frameId> out.png).
## Audit komponen vs tanpa-komponen (SELESAI)
Metode: render tiap frame 01-35 satu per satu (hapus frame lain, render --scale 1) dari figcraft_screens/pylearn_screens.figcraft (base, tanpa komponen) dan dari versi komponen; bandingkan piksel (|diff|>40). Hasil v35: 27 frame 0 px, sisanya sub-piksel; kini v39: **35/35 frame 0 piksel beda dari base**.
Perbaikan (akar masalah = teks/frame 'hug' atau 'fixed' di main component vs 'fill' di base, plus override tidak tembus ke instance bersarang):
- CARD/statbox (3685): teks t1/t2 (3686/3687) sizingH=fill -> frame 09 (1.57% -> 0).
- h1 raw jadi hug (ikat variabel warna) -> kembali sizingH=fill: 1658 (07), 2739 (27), 2756 (28), 3162 (35), 1825 (10); frame 09 h1 1780.
- Frame 04: teks tombol popover "LOREM +15 UT" tidak tembus dari prop t3 -> node.set text pada node bersarang 12355 = "MULAI +15 XP" (setProperties pada mirror 12354 TIDAK mengubah render; yang berhasil: node.set text pada teks anak bersarang).
- BADGE/lab-slide-badge quiz instance (frame 10,11,12,25,26): lebar instance tidak re-hug -> width numerik 237.
- CARD/rev-card: layer rev-q fixed 257 -> fill di semua varian (3762, 5488, 5498) -> frame 20.
- Komponen BARU: SHAPE/pulse ring (13744, clip=false; dipakai 03/04: instance 13747, 13749) dan OVERLAY/scrim (13746; frame 21: 13751). Catatan: component.create pada >1 id membungkus semuanya jadi 1 komponen -> buat satu per satu; hasilnya komponen membungkus node asli.
- COMPONENTS.md diregenerasi.
## Raw yang masih tersisa (bukan komponen; struktural/typografi)
body/options/bank/.center/mat-unit/mat-topics/rev-page dll (wadah layout), teks h1/p/lab-desc/lab-muted/rev-sub/b/lbl/h2/lab-tag (tipografi), 'ic'+'res' (rev-card result row, frame 20/24), INPUT/arrange (40-42), lab-stack (23/30/58). Kandidat komponen berikutnya: ic/res row (20/24), lab-stack.
## BELUM
1. Frame 36-58 (state baru) belum dibandingkan piksel vs ref dasar (tak ada base tanpa-komponen); cek 0px terhadap frame induk 16/17/18/19/25/26/13/23 + ref.
2. Slot Filled sejajar 2-3px (v28 #3); lab-term varian Error belum dipakai (classic code salah-sintaks).
3. Tipografi bernama (h1/p/lab-desc) sebagai text style/komponen bila diinginkan.
## v31 (rapikan canvas) — file kerja: pylearn_screens_instances_v40.figcraft; render: pylearn_screens_canvas_v40.png
Frame 01-58 disusun per alur, kolom x=k*470 (gap 80), baris dengan label teks 28px di atasnya, jarak baris 56px, tinggi total 16143 (batas render 16384 -> jangan tambah baris tanpa memadatkan).
Baris: 1 Onboarding&Settings (01 53 02 06 54) | 2 Belajar/Materi scroll panjang (03 04 05) | 3 Reader/dialog/error (07 08 33 21 34 35) | 4 Ujian (09 10 39 25 11 38 51 52 26 / 12 43 44 45 13 57 27 28) | 5 Classic (14 15 16 36 47 48 17 37 49 / 50 18 40 41 42 19 46 55 56 / 29 20) | 6 Studio (22 23 58 30 31 32 24).
Label = node text di page (nama "label ..."). Isi frame tidak diubah.
