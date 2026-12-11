# HANDOFF v28 (baca v27 + v26 + v25 dulu; ini delta). File kerja: pylearn_screens_instances_v30.figcraft. Preview: new_states_rows.png (4 baris: y=12200, 13300, 14400, 15500)
## Setup (sudah teruji di sesi ini)
unzip handoff_v27_full.zip -> folder h; cd h; bash setup.sh; cp fonts/*.ttf ~/.fonts; fc-cache -f; cp work/env.sh ./env.sh (isi: export BIN=<path figcraft-cli>); ln -s h /home/claude/w/handoff; cp pylearn_screens_instances_v30.figcraft /tmp/v27.figcraft; cd work. v27lib.py: ganti path sys.path.insert ke '.'. Render: $BIN render F -o page.png --scale 1 (tanpa --no-system-fonts).
## Selesai di v28 (semua dari instance komponen, 0 hack)
Baris y=14400 (frame baru): 47 Classic choice right (x0) | 48 Classic choice wrong (470) | 49 Classic cloze right (940) | 50 Classic cloze wrong (1410) | 51 Exam quiz 2 cloze right (1880) | 52 Exam quiz 2 cloze wrong (2350)
- Choice right: Option Right 4197 (instance.swap) + Footer Verdict=Good t1 "Benar!". Choice wrong: opsi benar=Right 4197, pilihan salah=Wrong 4199, Footer Bad t2 "Jawaban: Hello".
- Cloze: slot tetap Filled (di app slot tidak berubah warna setelah verdict, hanya chip bank). Chip benar=Chip Right 4207, chip salah=Chip Wrong 4209 (swap + sizingH hug); slot t1 = jawaban yang dipilih; Footer Good/Bad.
- Slot Filled (4269): font teks kini 16.8 bold (sama kode) + textAutoResize; lebar instance diset manual = len*10.08+1.24 (instance Filled di frame 37/49-52). Layer 'btn danger' di Footer Good (4218, 11583) di-rename 'btn primary' (di app Good = btn primary biru, memang benar).
- Frame 36-46 dirender ulang & dicek visual: 36-46 OK.
## Tambahan (lanjutan sesi yang sama) — baris y=15500
- 53 Onboarding name filled (x0): TextInput varian BARU State=Filled (dari Focus, teks putih; id 13300) t1 "Budi" + Footer Verdict=Ready t1 "LANJUT". Cocok.
- 54 Settings name changed (x470): BUTTON/settings-save-btn kini component set (State=Disabled 3292 / State=Active 13365: fill #4BB0F6 + shadow #4099D6, label putih); instance bersarang di-swap ke 13365; teks input diubah via node.set text "Budi Santoso" (override teks, bukan detach). Cocok dengan ref 06.
- Teknik: component.addVariant tanpa property (hanya id) mengubah main lepas jadi set "Property 1=*"; lalu rename varian via node.set name. combineVariants gagal ("select components only"). Instance bersarang di frame hasil dup dicari lewat walk children (source = id di main), bukan finds source==main.
## BELUM (urut prioritas)
1. Classic code (19) benar/salah: LabEditor Typed + output terminal (CODE/TermCard / lab-term) + Footer Good/Bad (frame 46 = selected). Exam arrange 44/45 sudah ada.
2. Selected lain: Studio code tab (23) kode terketik, Exam case study (13) kode terketik. (Onboarding 01 & Settings 06 SELESAI = frame 53/54.)
3. Slot Filled: kotak slot tampak ~2-3px lebih rendah dari baris kode (di ref sejajar) -> cek override y/cross_align di CODE/TERMINAL/code instance (nested 12382/12380); lebar slot manual -> idealnya varian hug.
4. Cek 0 px frame 36-52 vs referensi (tools/refcmp.py hanya untuk 35 layar polos; frame state baru bandingkan dengan ref dasar 16/17/18/19/25/26).
5. Regenerasi COMPONENTS.md (work/docs.py) setelah semua selesai.
## Catatan teknis baru
- instance.swap pada Choice "Usage=*" tidak punya State -> swap ke 3373/4205/4207/4209 (Chip) atau 4195/4197/4199 (Option). node.set sizingH:hug hanya untuk node auto-layout/teks (instance slot: set width numerik). convert JSON: props instance ada di n['kind']['props'], bukan n['props'].
- dup() map hanya mencakup id instance turunan -> pakai m[str(old_id)] untuk anak (bekerja untuk slot/chip/footer).
