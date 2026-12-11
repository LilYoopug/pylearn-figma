# HANDOFF v3 (read HANDOFF.md for rules/CSS facts, this file = delta; session 3)
## Done & wired in v2/bAll.py (auto-places placeholders for missing screens; run: `python3 run2.py bAll` from this folder after ./setup.sh)
- b01_02: 01,02 | b10_26: 10,11,12,25,26 | b27_28_21_34_35: 27,28,21,34,35 (also exports s14/run_chip/classic_head/play_icon) | b14_29: 14,15,16,17,18,29 (exports term(), cquiz(), cfoot()).
- Verified visually (ref|mine): 10,25,27,21,14 near-identical; 15-18,29 checked at 50% zoom only (minor). 11,12,26,28,34,35 NOT re-viewed after build.
- Output now: v2/out.figcraft (35 top-level frames, 1 page, 0 errors); undone screens are empty frames named "NN ... (TODO)" with correct height.
## Still TODO (in suggested order)
09 & 13 (ModuleExamPage intro/case study; read src/features/Lesson/ModuleExamPage.tsx + index.css .statbox/.lab-tag/.ob-obj-*), 19 (classic code editor: CodeEditor.tsx), 20 & 24 (summary: .res/.rev-*), 22/23/30/31/32 (MateriKodeLessonPage.tsx + studioLessons.ts u1l5), 03/04/05/07/08/33 (Learn/Materi + curriculum.ts/materiData.ts), 06 (SettingsPage.tsx), final LAYOUT.md + final copy to pylearn_screens.figcraft + page PNG.
## Tips learned
- Add a new batch file `v2/bXX.py` exposing FR (frame names must start with 2-digit screen no.), then add its module name to BATCHES in v2/bAll.py. Compare: see how stitch is done = cmp.py NN,idx,<all heights> (idx = screen no.-1 in bAll order; heights = bAll.HEIGHTS).
- Dim heart: grayscale + opacity .55 blended on BG (b27_28_21_34_35.heart_dim). Free-frame overlay (scrim+sheet): F([...]) with children x/y set.
- Classic progress = slideIdx/len(slides); feedback msg = `${answer} — ${why}`.
