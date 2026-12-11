# HANDOFF — PyLearn → FigCraft rebuild (read this first, then do the job)

## 0. What the user wants (final, after corrections)
ONE file `pylearn_screens.figcraft` with ONE page ("PyLearn Screens") and 35 top-level frames (390px wide, heights = the reference PNG heights),
one per screen 01..35, **1:1 visually near-identical** to the app. Plus one whole-page PNG render. Full original brief: ORIGINAL_TASK.md.
User corrections you MUST respect:
1. The PNGs in `refs/` are ONLY for visual verification. Shapes, sizes, spacing, text, colors, icons come from the CODE (`repo/src/index.css`, `src/features/**/*.tsx`, `src/components/Icons.tsx`). Do not eyeball/invent. Invented copy = failure (v1 did this and the user called it "jelek banget").
2. Do NOT run the app / npm / playwright / browser. The task is the FigCraft file; read the source, don't execute it.
3. Do not modify the app repo (read only).
4. User writes Indonesian; answer in Indonesian, be concise and honest about what is unverified.

## 1. State right now (updated session 2)
- DONE v2: 01, 02 (`v2/b01_02.py`) and 10, 11, 12, 25, 26 (`v2/b10_26.py`, uses new `v2/comp.py`). 10 & 25 verified side-by-side = near-identical; 11/12 checked once, fixes applied (timer text, progress, hint 14.4px, forced wrap on 11 title) but NOT re-viewed after the last fix.
- `v2/comp.py` (import `from comp import *`, it re-exports fl.py): `scale_path` (SVG path scaler, arc flags safe — flags must be space-separated "0 1"), `heart`, `close_icon`, `speaker`, `code_block(code, blank)` (per-token absolute text nodes, Liberation Mono 16.8px, colors kw blue/str green/num gold/com dim; slot dashed gold), `opt(label,state)`, `chip`, `wrapper(items,state_fn)` (manual flex-wrap), `badge`, `timer`, `bar2` (min 6px), `exam_head(prog,hearts,warn,tm)`, `fb_footer(idle|bad|good, answer)`.
- `cmp.py`: `python3 cmp.py NN,idx,h0,h1,...` writes `v2/cmp_NN.png` (ref | mine). idx = position of the frame in the run list, h* = heights of ALL frames in run order.
- Lesson learned: text needs `lh="150%"` where CSS inherits body line-height 1.5 (opts/chips), otherwise boxes come out ~10px short. Ref images use text-wrap:balance for h1 → insert "\n" manually.
- NOT DONE: 03–09, 13–24, 27–35. Next suggested: 27/28 (fail), 09 & 13 (exam intro/case study), 14–19, 29 (classic), 20, 24, 22/23/30–32 (studio), then learn/materi (03,04,05,07,08,33), 06, 21, 34, 35.
- The final run needs ALL 35 frames in order (run2.py positions by index). For unfinished screens use a placeholder `screen("NN todo",[],H_of(NN))` so positions stay right; run `python3 run2.py b01_02 b10_26 ...` only works in screen order → write a `bAll.py` that assembles FR sorted by screen number.
- `v1_stale/` = first attempt, do not reuse.

## 2. Setup (≈1 min)
```
unzip this zip; cd figcraft_screens
./setup.sh         # downloads figcraft CLI (latest release, sha256+GPG verified), clones repo -> ./repo, unzips refs if missing
```
If GitHub API is rate-limited, setup.sh already uses the release-page redirect. Network allow-list had github.com, release-assets.githubusercontent.com, raw.githubusercontent.com. If the CLI version isn't 0.20.0 edit `C=` in `run2.py`.
Refs: `refs/01_*.png … 35_*.png` + `refs/SCREENS.md` (component states per screen = the spec). Original upload name: pylearn_screens_all.zip (not included here if too big; refs/ has its contents).

## 3. Workflow (proven)
1. `v2/fl.py` = DSL that mirrors CSS with auto layout: `V()/Hh()/F()` (column/row/free frame), `tx()`, `rect()`, `ell()`, `btn()`, `bar()`, `lhead()`, `foot()`, `screen()`, `body()`, `h1()`, `labdesc()`, `ob_input()`, `tier_card()`, `x_btn()`, `arrow_left()`, `vec()`. Tokens = `:root` in index.css (dark theme).
2. Write one module per batch, e.g. `v2/b03_08.py`, exposing `FR=[frame_dict,...]` in screen order. Put each screen in a function; reuse components.
3. `python3 run2.py b01_02 b03_08 ...` (module names from v2/) → builds `v2/full.json`, creates `v2/out.figcraft` from 00_init.json, runs all frames in ONE sequential run, renders `v2/page.png`. Layout grid: x = 0,470,940,1410,1880,2350,2820 (7 cols, 80px gaps), rows wrap below tallest frame. **Frames are placed by index in the list → keep all 35 in order or positions shift.** (Rebuild-from-scratch every time = no corrupt/partial file; only one writer ever.)
4. Verify: crop each frame from `v2/page.png` (x,y from grid) and put it beside `refs/NN_*.png` (PIL side-by-side), look at it, fix. Max 2 fix passes per screen, then record in REPORT.md and move on.
5. Final: copy `v2/out.figcraft` → `pylearn_screens.figcraft`, render `pylearn_screens_page.png` (`render … --scale 1 --no-system-fonts`), `info --json` must show 1 page / 35 topLevel. Write `REPORT.md` with a row per screen (match / minor diff / major diff / UNSUPPORTED) + `LAYOUT.md` (frame id,x,y).
6. Always `--no-system-fonts`, `--scale 1`.

## 4. CSS facts already extracted (index.css) — reuse, don't re-derive
- Tokens: bg #141f24 panel #202f36 panel2 #121f25 line #37464f mute #52656d dim #adaeae green #58cc04 green-d #59a700 blue/accent #4bb0f6 accent-d #4099d6 accent-soft #1a2f3b pink #f886d0 gold #fec700 orange #f5a632 red #ff4c4b red-d #c43a39 good-bg #1d3a14 bad-bg #3b1f20 warn-bg #fec70014 code-bg #121f25 code-bar #0e181d code-dim #9fb2bc lock #37464f lock-d #2b383f. Body font 700 16px/1.5.
- `.btn`: min-h 48, min-w 124, pad 12/18, border 2 transparent, radius 14, 15.2px/1.1 UPPERCASE ls .04em, shadow `0 4px 0`. primary/blue bg accent shadow accent-d; danger red/red-d; **sec = bg panel2, border line, shadow line, text WHITE**; ghost transparent no shadow text accent (ghost.red #ff4c4bb3); disabled bg line, text mute, no shadow.
- `.lhead` pad 18/20 gap 14; `.x` pad 6; `.bar` h16 radius 99 bg line, `i` accent + `::after` highlight (l/r 8, top 4, h4, #fff5); `.hearts` red 1.2rem; `.snd` ml auto pad 6/8 radius 10 bg panel.
- `.body` pad 12/20/160, gap 22 (onboarding gap 18). `.prompt` 24px/1.15. `.lab-desc` 15.68px/1.48 dim. `.code` pad 20/22 radius 16 border 2 line mono 1.05–1.25rem/1.7 bold (390px → 16.8px); `.slot` dashed gold.
- `.opt`: border 2 line, **border-bottom 5**, radius 16, pad 18/20, 17.6px, bg none; `.on` accent border/accent-soft bg/accent text; `.right` green border/good-bg/green text; `.wrong` red/bad-bg/red text. `.chip` pad 9/16 radius 14 16.8px same states; `.bank,.line` flex wrap gap 10; `.line` min-h 64 border-top/bottom 2 line.
- `.foot` fixed bottom, pad 18/20, border-top 2 line; `.good` good-bg/green; `.bad` bad-bg/red; `.fb strong` 1.4rem; idle: single wide btn.
- `.footnav` h68 border-top 2, pad 0 12, space-around; `.navbtn` pad 10/14 radius 14, active = accent text, accent-soft bg, accent-d border.
- `.tile` 62px radius 18; done/cur bg hue + `inset 0 2px 0 #ffffff30, 0 5px 0 shade`; jump = panel2 + hue border + shade shadow; locked = panel2 + line border + lock-d shadow; grid 3 cols, gx clamp(36px,15vw,58px)=58 → at 390: 36..58 (15vw=58.5→58), gy 54. `.unitbanner` radius 18 min-h 62 bg hue shadow `0 5px 0 shade`, text pad 8/18, icon cell 72px with left border. Lines in `.tile-cell[data-dir]::after` 4px.
- `.res` pad 10/6 radius 16 border 2, `b` 1.6rem; results grid 3 cols gap 10 max 380. `.sheet` panel2, pad 28/24, radius 22 22 0 0, border-top 2; `.scrim` #000b.
- Onboarding: `.ob-input` pad 14/16 radius 16 border 2 line (focus accent) bg panel2 17.6px; `.ob-tier-card` pad 16/18 radius 18 border 2/bottom 5, `b` 1.2rem, p .95rem dim; `.ob-timer` pad 4/10 radius 10 bg panel border 2 line gold .95rem (warn: red/bad-bg); `.ob-obj-card` border 2 accent bottom 4 radius 18 bg panel2 pad 18; `.ob-obj-row` pad 10/12 radius 12 border 2 line bg bg .94rem; dot 24px radius 8.
- STILL TO READ for the rest: index.css lines ~200–400 (lab-*, mat-*, settings-*, rev-*, unit/tile hues, popover, navbtn), and TSX: LearnPage, MateriPage, MateriReaderPage (+materiData.ts for REAL copy), SettingsPage, ClassicLessonPage, Exercise, ModuleExamPage, MateriKodeLessonPage, LessonPage, Layout.tsx (nav), Code.tsx/CodeEditor.tsx (syntax colors t-kw/t-fn/t-str/t-num, line numbers), lesson data under src/data. Take every string from there.
- Icons: `src/components/Icons.tsx` (SVG paths; Close/Lock/Check/Play/Alert/Speaker/Trophy/Star/Arrow/Nav*/Mod*). Heart/Bolt/Target are `src/assets/*.svg` (convert the path data to vectors, or `file.import` svg). Convert each to `vec()` with pre-scaled path coordinates (see `arrow_left`: absolute M/L only; write a small SVG-path scaler for relative commands/arcs — arc flags must not be scaled).

## 5. Screen plan (spec = refs/SCREENS.md; heights = PNG heights)
Heights: 03/04=3629, 05=6809, 08/33=1669, 09/27/28=914, 13=977, 20=1198, 22=944, 24=985, 30=948, 31=1000, 32=1108, rest 844.
Suggested batches (user's original A–E are fine; this order shares components): quiz/exam (10,11,12,25,26) → classic (14–19,29) → intro/fail/summary (09,13,20,24,27,28) → studio (22,23,30,31,32) → learn/materi (03,04,05,07,08,33) → settings/dialog/not-found (06,21,34,35).
User rule for screens > ~1200px (03,05,33): original brief says build only first viewport + mark rest UNSUPPORTED; previous session proposed building 03/04/08/33 in full and only truncating 05. User has NOT confirmed — default to the brief's rule or build full if cheap (generator makes tile grids cheap); say which in REPORT.md.
Fixed footers (foot/footnav) sit at the viewport bottom (y=H_viewport-height, i.e. 844-…) even in full-page screenshots; in 03/05 the PNG shows nav mid-image — match the PNG.

## 6. If you have sub-agents (Haiku)
Give each: CLI_NOTES.md, fl.py, the batch's PNGs + SCREENS.md entries + the relevant TSX/CSS paths; ONE writer at a time to out.figcraft (strictly sequential batches); each returns a `v2/bNN_MM.py` with `FR`. Lead only plans/verifies. Never have two processes write the file.

## 7. Known approximations to report at the end
DIN not loadable → Roboto 700 / Liberation Mono; animations (pulse ring, shake, heartpop, rise) static; `sparklefx`/lottie not reproduced; hover/pressed states not drawn except where a PNG shows them.

## 8. Final message to user must state
how many screens match / have diffs / UNSUPPORTED, which fonts were approximated (DIN fell back), anything unverified. Indonesian.
