# PyLearn — Screen Index and Component States

Source: `LilYoopug/pylearn-prototype` (commit `cebe540`). Mobile viewport 390px wide. Dark theme unless noted. Light theme and the shared exercise screen (`Exercise.tsx` as a `Session` fallback) are not included.

Routes come from `src/App.tsx`. A new user (not onboarded) only sees `/`, `/onboarding`, and redirects. An onboarded user sees the Layout routes (`/`, `/materi`, `/settings`) plus `/lesson/:id`, `/exam/:unitId`, `/materi/:id`.

---

## How to read the component states

Each component below is a "component set" in Figma terms. Properties are listed as `Property = value`. A state is only listed when the source code defines it. Hover and pressed states come from `src/index.css`.

---

## Shared component library

### Button (`.btn`) — `src/index.css` lines 127–137

| Property | Values |
|---|---|
| Type | `primary` (accent fill), `blue` (accent fill, same as primary), `danger` (red fill), `sec` (panel fill, bordered), `ghost` (transparent, accent text), `ghost red` (transparent, red text), `out` (settings reset), `wide` (width 100%) |
| State | `default`, `hover` (brightness 1.05, not for ghost), `pressed` (translateY 3px, no shadow), `disabled` (line-gray fill, muted text, no shadow) |

Used on: every screen with a CTA. Disabled instances appear on the onboarding name step, the exam quiz PERIKSA before a choice is picked, the materi reader BERIKUTNYA, and the Settings SIMPAN button before a change.

### Option (`.opt`, quiz choice) — `src/index.css` lines 153–161

| State | Trigger in code |
|---|---|
| `default` | Not selected, not locked |
| `hover` | Mouse over, not disabled (panel fill) |
| `on` (selected) | `value === option`, verdict is null (accent border, accent-soft fill) |
| `right` | Verdict shown, option equals the correct answer (green border, good-bg) |
| `wrong` | Verdict shown, option was the picked wrong answer (red border, bad-bg, shake) |
| `disabled` | Verdict already set (`locked` / `verdict !== null`). Options still show `right` or `wrong` |

### Chip (`.chip`, cloze bank and arrange tokens) — `src/index.css` lines 153–161

Same states as Option (`default`, `hover`, `on`, `right`, `wrong`, `disabled`). Cloze uses the `.bank` row. Arrange uses `.bank` (unpicked tokens) and `.line` (the answer line). `.line` has `default`, `right`, `wrong`.

### Feedback footer (`.foot`) — `src/index.css` lines 166–170

| State | Look | Content |
|---|---|---|
| `idle` | Neutral background | Only the PERIKSA button (disabled until a choice is picked) |
| `good` | green border, good-bg | "Benar!" + sparkle + LANJUT (primary) |
| `bad` | red border, bad-bg | "Kurang tepat" + "Jawaban: ..." + LANJUT (danger) |

### Hearts (`.hearts`) and timer (`.ob-timer`)

| Component | State | Condition |
|---|---|---|
| Hearts | default (red count) | Shows remaining hearts; `heartpop` animation when count changes |
| Timer | `default` | `timeLeft > 30` |
| Timer | `warn` (red) | `timeLeft <= 30` |

### Progress bar (`.bar`)

States: width from 4% minimum to 100%. No separate visual state.

### Result card (`.res`) — `src/index.css` lines 187–188, 382–384

Variants: `acc` (green, accuracy), `blue` (correct count), `bad` (red, mistakes > 0), `mute` (line, no mistakes), `xp`, `str`.

### Review card (`.rev-card`), pill (`.rev-pill`), row (`.rev-row`)

| Component | States |
|---|---|
| `rev-card` | `good` (correct), `bad` (wrong) |
| `rev-pill` | `good` ("Benar" / "0x salah" green), `bad` ("Salah" red), `warn` (gold) |
| `rev-row` | default ("Jawaban kamu"), `bad` (user's wrong answer, red label), `good` ("Jawaban yang benar", green label) |

### Learn tile (`.tile`) — `src/index.css` lines 73–81

| State | Look | Condition (`LearnPage.tsx` lines 142–191) |
|---|---|---|
| `done` | Filled hue, white icon | Lesson id in `completed` |
| `cur` | Filled hue, dashed pulsing ring | First lesson not completed |
| `jump` | Outlined hue, arrow icon | First tile of a unit when the previous unit is unlocked and this lesson is locked; links to `/exam/...?jumpTo=` |
| `locked` | Gray fill, muted | Not done and not current |
| `exam` | Full-width tile (`.tile.exam`) | Exam lesson |
| `pressed` | translateY 5px | `:active` |

Also: `tile-tip` ("MULAI" / "LOMPAT KE SINIT" badge) appears on the current tile and the jump tile.

### Popover (`.popover`) — `src/index.css` lines 86–92

| State | Look |
|---|---|
| `default` | Hue-filled bubble with title, description, buttons |
| `locked` | Panel fill, bordered, muted text |

Popover buttons: `go` (enabled, accent), `alt` (done lessons: "Ulangi"), `off` (locked, `disabled`).

### Navigation (`.navbtn`) — `src/index.css` lines 37–39

| State | Look |
|---|---|
| `default` | dim icon |
| `active` (current route) | accent icon, accent-soft fill, accent-d border |

### Onboarding tier card (`.ob-tier-card`) — `src/index.css` lines 348–354

| State | Look |
|---|---|
| `default` | panel2 fill |
| `hover` | panel fill, accent-d border |
| `on` (selected) | accent-soft fill, accent border, accent title |

### Exam objective row (`.ob-obj-row`)

| State | Dot | Condition |
|---|---|---|
| `idle` | number | Before "UJI COBA" |
| `pass` | ✓ | objective check passed |
| `fail` | ✕ | objective check failed |

### Studio help card (`.lab-help-card`)

| State | Condition |
|---|---|
| `locked` (lock icon, "N percobaan salah lagi untuk membuka") | `wrongTries < 3` for Petunjuk, `< 6` for Solusi |
| `open` (check icon, "Terbuka", hint text or solution code) | `wrongTries >= 3` / `>= 6` |

### Studio tab (`.lab-mk-tab`)

| State | Look |
|---|---|
| `default` | outlined |
| `on` (selected) | accent fill |

Tabs: `Materi`, `Kode`.

### Studio terminal card (`.lab-term-card`)

| State | Condition |
|---|---|
| `default` | no submit yet |
| `good` | `submitMsg.ok === true` |
| `bad` | `submitMsg.ok === false` |

Verdict box (`.lab-verdict`): `good` / `bad` with the message.

### Materi topic row (`.mat-topic`) — `src/index.css` lines 289–300

| State | Condition |
|---|---|
| `done` (icon filled hue, "Selesai · N bagian") | lesson in `completed` |
| `cur` (icon filled, "MULAI KUIS") | first not completed |
| `lock` (icon gray, row `locked` opacity .65, button `disabled`) | not done and not current |
| `open` (border hue, expanded synopsis) | row expanded |

### Materi reader buttons (`.mat-foot-btn`)

| Button | States |
|---|---|
| Sebelumnya | `sec` default; enabled when there's a previous topic (otherwise goes to `/materi`) |
| Mulai Kuis / Latihan | `pri` default. Label switches to "Latihan" when the topic is done |
| Berikutnya | `sec` `disabled` when no next topic or next topic is locked; shows lock icon while disabled |
| Selesai | shown on the last topic instead of Berikutnya |

### Settings

| Component | States |
|---|---|
| Theme choice (`.settings-choice`) | `default`, `on` (selected) |
| Accent swatch (`.settings-swatch-btn`) | `default`, `on` (check) |
| SIMPAN (`.btn.primary.settings-save-btn`) | `disabled` until name changes, then enabled |
| RESET PROGRES (`.wide.out`) | default; opens confirm sheet |

### Exit sheet (`.scrim .sheet`)

Two buttons: `LANJUT BELAJAR` (blue, enabled, autofocus) and `AKHIRI PELAJARAN` (ghost red).

---

## Screen index

Each entry lists the file, the page, the route or path to reach it, and the components with their state in that image.

### 01_onboarding_name.png — Onboarding, name step
- Route: `/` (not onboarded) or `/onboarding`. Source: `OnboardingPage.tsx`.
- Components:
  - Progress bar: default (about 40%)
  - Heading "Siapa nama panggilanmu?"
  - Text input (`.ob-input`): empty, focused (accent border), placeholder "Masukkan nama panggilan..."
  - LANJUT (primary): **disabled** (name is empty)

### 02_onboarding_level.png — Onboarding, level step
- Route: same onboarding page, after a name is entered.
- Components:
  - Back arrow (`.x`): default
  - Progress bar: about 100%
  - Tier cards: Pemula, Menengah, Mahir. All `default` (none selected in this image)

### 03_learn_home.png — Learn path (home, full page)
- Route: `/` (Layout index → `LearnPage`).
- Components:
  - Sticky header "Belajar"
  - Unit banner: Unit 1 "Dasar Python" (current unit)
  - Tiles: first tile `cur` (star icon, "MULAI"), others `locked`
  - Unit 2–7 section headings with `jump` tile on each first tile ("LOMPAT KE SINIT")
  - Exam tile: `locked`
  - Footer nav (`.footnav`): Home `active`, Materi `default`, Settings `default`
  - Note: the footer nav sits mid-image because the screenshot is full-page. Fixed footers always land at the viewport bottom.

### 04_learn_lesson_popover.png — Learn path with popover
- Route: `/`, tapping the current tile.
- Components: same as 03, plus
  - Popover (`default`): title "print() & Komentar", "Pelajaran 1 dari 10", button "MULAI +15 XP" (`go`, enabled)

### 05_materi_list.png — Materi list (full page)
- Route: `/materi`. Source: `MateriPage.tsx`.
- Components:
  - Unit head (`.mat-unit`) for each unit
  - Topic rows: `done` (u1l1 completed in this capture), `cur` (u1l2), `lock` (others, disabled button)
  - Expanded row (`open`) shows synopsis, tag pills, MULAI KUIS (`btn primary`), LATIHAN (`btn sec`)
  - Footer nav: Materi `active`

### 06_settings.png — Settings
- Route: `/settings`. Source: `SettingsPage.tsx`.
- Components:
  - Name input with value "Budi"
  - SIMPAN: **disabled** (no change)
  - Theme choice: Gelap `on`, Terang `default`
  - Accent swatches: 10 colors. Blue `on` (check). Others `default`.
  - RESET PROGRES (`out`): `default`
  - Footer nav: Settings `active`

### 07_materi_reader_locked.png — Materi reader, locked
- Route: `/materi/u1l2` while u1l1 is still current (u1l2 not unlocked).
- Components:
  - Lock icon, "Topik Terkunci", message "Selesaikan level sebelumnya untuk membuka String & Tanda Kutip."
  - KEMBALI KE MATERI (primary, enabled)

### 08_materi_reader_current.png — Materi reader, current topic
- Route: `/materi/u1l1` (u1l1 is current, not done).
- Components:
  - Header with back arrow and title "print() & Komentar"
  - Topic card (`default`)
  - Sections: "1. Menampilkan Output dengan print()" and "2. Komentar dengan #" with `Jalankan Contoh` (`ghost`)
  - Warning box ("Perhatian")
  - Sandbox: JALANKAN KODE (`blue`, enabled), Reset (`chip`)
  - Footer: SEBELUMNYA (`sec`, enabled), MULAI KUIS (`pri`, enabled), BERIKUTNYA (`sec`, **disabled**, lock icon)

### 09_exam_intro.png — Exam intro
- Route: `/lesson/u1l10` or `/exam/u1` (intro stage). Source: `ModuleExamPage.tsx`.
- Components:
  - Close (`.x`): default
  - Trophy hero, tag "UJIAN AKHIR MODUL" (`lab-tag blue`)
  - Title "Ujian Unit 1 · Dasar Python"
  - Four statboxes: 4 Kuis, 1 Studi Kasus, 03:00, 3 Nyawa
  - KEMBALI (`sec`, enabled), MULAI UJIAN (`primary`, enabled)

### 10_exam_quiz_1_choice.png — Exam quiz 1 (choice), before answer
- Route: after MULAI UJIAN on `/lesson/u1l10`.
- Components:
  - Header: close, progress bar, timer (`default` 02:59), sound, hearts (3)
  - Badge "KUIS UJIAN · 1/4 (TANPA MATERI)"
  - Prompt and code block
  - Options: four `default`
  - PERIKSA: **disabled** (nothing picked)

### 11_exam_quiz_2_cloze.png — Exam quiz 2 (cloze), before answer
- Route: after quiz 1 advances.
- Components:
  - Badge "2/4"
  - Code with blank (`___`, dashed gold)
  - Chips (bank): int, float, str, round, all `default`
  - PERIKSA: **disabled**

### 12_exam_quiz_4_arrange.png — Exam quiz 4 (arrange), before answer
- Route: after quiz 3.
- Components:
  - Badge "4/4"
  - Answer line `default`, hint "Ketuk potongan sesuai urutan"
  - Token bank: true, =, is_ready, True (`chip`, `default`)
  - PERIKSA: **disabled** (no tokens placed)

### 13_exam_case_study.png — Exam case study
- Route: after quiz 4, MULAI STUDI KASUS.
- Components:
  - Objective card with two rows: `idle` (1, 2)
  - Filename tab "ujian_case.py", Reset (`chip`)
  - Code editor (`default`, cursor at Baris 1)
  - UJI COBA (`blue`, enabled)
  - KIRIM UJIAN (`primary`, enabled)
  - Terminal: empty placeholder

### 14_classic_study_runnable.png — Classic lesson, study slide
- Route: `/lesson/u1l1`, slide 1. Source: `ClassicLessonPage.tsx`.
- Components:
  - Header: close, progress bar, sound, hearts (5)
  - Title, body, code block
  - Jalankan Contoh (`ghost`)
  - PAHAM, LANJUT (`blue`, enabled)

### 15_classic_study_runnable_output.png — Classic study with run output
- Route: `/lesson/u1l1`, slide 1 after Jalankan Contoh.
- Components: same as 14, plus Output panel (`>_ Output`) with lines "Hello, Python!" and "7".

### 16_classic_choice.png — Classic choice, before answer
- Route: `/lesson/u1l1`, slide 3.
- Components:
  - Prompt, code block
  - Options: Hello, hello, print, Error (all `default`)
  - PERIKSA: **disabled**

### 17_classic_cloze.png — Classic cloze, before answer
- Route: `/lesson/u1l1`, slide 4.
- Components: blank in code, chips print, show, echo, say (`default`), PERIKSA **disabled**.

### 18_classic_arrange.png — Classic arrange, before answer
- Route: `/lesson/u1l1`, slide 6.
- Components: answer line `default`, token bank `)`, 42, echo, (, print (`chip`, `default`), PERIKSA **disabled**.

### 19_classic_code.png — Classic code slide, before run
- Route: `/lesson/u1l1`, slide 7.
- Components: editor with `# Cetak Hello, Py!`, JALANKAN (`blue`, enabled), PERIKSA (`primary`, enabled, footer `idle`)

### 20_classic_summary.png — Classic lesson summary
- Route: `/lesson/u1l1` after the last slide.
- Components:
  - Trophy header, "print() & Komentar selesai"
  - Result cards: 100% (`acc`), 4/4 Langsung benar (`blue`), 0 Percobaan salah (`mute`)
  - Review cards: four `good` cards, each with a "Benar" pill (`good`)
  - KEMBALI (`sec`), LANJUT (`primary`)

### 21_lesson_exit_dialog.png — Exit confirmation
- Route: any lesson, tap the header close (`.x`).
- Components:
  - Sheet with warning icon
  - LANJUT BELAJAR (`blue`, autofocus, enabled)
  - AKHIRI PELAJARAN (`ghost red`)

### 22_studio_materi_tab.png — Studio lesson, Materi tab
- Route: `/lesson/u1l5` (studio, "Angka: int & float"). Source: `MateriKodeLessonPage.tsx`.
- Components:
  - Tabs: Materi `on`, Kode `default`
  - Mission card "Misi" with expected output 38
  - Help cards: Petunjuk `locked` ("3 percobaan salah lagi untuk membuka"), Solusi `locked` ("6 percobaan salah lagi untuk membuka")
  - Pips: 0 of 3 filled, 0 of 6 filled

### 23_studio_code_tab.png — Studio lesson, Kode tab
- Route: `/lesson/u1l5`, tab Kode.
- Components:
  - Tabs: Materi `default`, Kode `on`
  - Editor (`script.py`), Salin, Reset
  - JALANKAN (`blue`, enabled), KIRIM (`primary`, enabled)
  - Terminal: `default` (placeholder text)

### 24_studio_completed.png — Studio completed
- Route: `/lesson/u1l5` after a correct KIRIM.
- Components:
  - Trophy, "Angka: int & float selesai"
  - Result cards: 100% (`acc`), 0x Percobaan salah (`mute`), 0 Riwayat error (`mute`)
  - Code comparison blocks: Kode Kamu (Salin), Output Kodemu, Solusi Referensi (Salin)
  - Review pill "0x salah" (`good`)
  - Note box "Tidak ada error sebelumnya" (`good`)
  - KEMBALI (`sec`), LANJUT (`primary`)

### 25_exam_quiz_1_wrong.png — Exam quiz 1, wrong answer
- Route: `/lesson/u1l10`, quiz 1 after picking 53 and PERIKSA.
- Components:
  - Option "8": `right`
  - Option "53": `wrong`
  - Other options: `disabled`
  - Hearts: 2 (one lost)
  - Footer: `bad` ("Kurang tepat", "Jawaban: 8"), LANJUT (`danger`)
  - Timer `default` (02:59)

### 26_exam_quiz_3_choice.png — Exam quiz 3 (choice), before answer
- Route: after quiz 2.
- Components: question "Apa hasil dari 17 // 5?", code `print(17 // 5)`, options 3, 3.4, 2, 12 (`default`), PERIKSA **disabled**, badge "3/4", hearts 2.
- Note: this is a different question from quiz 1, so it is not a duplicate.

### 27_exam_failed_hearts.png — Exam failed, out of hearts
- Route: `/lesson/u1l10` after three wrong quiz answers.
- Components:
  - Heart icon (dim)
  - Title "Nyawa Habis"
  - KEMBALI (`sec`, enabled), ULANGI UJIAN (`primary`, enabled)

### 28_exam_failed_timeout.png — Exam failed, timer expired
- Route: `/lesson/u1l10` when the 180s timer hits 0.
- Components: same as 27 with title "Waktu Habis!".

### 29_classic_wrong_answer.png — Classic wrong answer
- Route: `/lesson/u1l1`, slide 3 after picking hello and PERIKSA.
- Components:
  - Option "Hello": `right`
  - Option "hello": `wrong`
  - Other options: `disabled`
  - Footer `bad` ("Kurang tepat", explanation text), LANJUT (`danger`)
  - Hearts: 4

### 30_studio_incorrect.png — Studio incorrect (syntax error)
- Route: `/lesson/u1l5`, Kode tab, after KIRIM with the unfinished starter code.
- Components:
  - Tabs: Kode `on`
  - Editor, JALANKAN (`blue`), KIRIM (`primary`)
  - Terminal `bad` with "Baris 2: SyntaxError: unexpected character '='"
  - Explanation box with "Penyebab Python berhenti"
- Note: this is a syntax-error branch. A valid but wrong submission (failed check, no error) is not captured.

### 31_studio_hint_open.png — Studio hint open
- Route: `/lesson/u1l5`, Materi tab, after 3 wrong KIRIM.
- Components:
  - Petunjuk `open` ("Terbuka", hint text "Isi price = 9.50 dan count = 4 di baris 2 dan 3.")
  - Solusi `locked` ("3 percobaan salah lagi untuk membuka")
  - Pips: 3 of 3 filled (Petunjuk), 3 of 6 (Solusi)

### 32_studio_solution_open.png — Studio solution open
- Route: `/lesson/u1l5`, Materi tab, after 6 wrong KIRIM.
- Components:
  - Petunjuk `open`, Solusi `open` (solution code shown: price = 9.50, count = 4, print(price * count))
  - Pips: 6 of 6 filled

### 33_materi_reader_done.png — Materi reader, done
- Route: `/materi/u1l1` with u1l1 in `completed`.
- Components:
  - Same content as 08
  - Footer: SEBELUMNYA (`sec`, enabled), LATIHAN (`pri`, enabled, label changed from MULAI KUIS), BERIKUTNYA (`sec`, enabled because u1l2 is now unlocked)

### 34_lesson_not_found.png — Lesson not found
- Route: `/lesson/tidak-ada`. Source: `LessonPage.tsx`.
- Components: text only, "Pelajaran tidak ditemukan." No buttons. Note: the page has no back button.

### 35_topic_not_found.png — Topic not found
- Route: `/materi/tidak-ada`.
- Components:
  - Title "Topik tidak ditemukan"
  - Text "Kembali ke Materi untuk memilih modul yang tersedia."
  - KEMBALI KE MATERI (`primary`, enabled)

---

## Not covered

- Light theme and accent colors other than blue (Settings has the picker, but no screenshots were taken with other accents).
- Exam screens for Units 2–7. The screens above are from Unit 1 only.
- The shared exercise screen (`Exercise.tsx` used as the `Session` fallback). No lesson routes to it, so it can't be captured without changing code.
- Valid-but-wrong studio submissions (the failed-check branch).
