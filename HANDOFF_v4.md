# HANDOFF v4 (session 4). Read HANDOFF.md (rules/CSS) + HANDOFF_v3.md (tips) first; this = delta.
## Setup changes
- setup.sh's TAG lookup FAILS in cloud (no redirect). Do manually: add_repo tool for LilYoopug/pylearn-prototype (git clone --depth 1 -> ./repo) ; CLI: curl -sL -O https://github.com/storytold/figcraft/releases/download/v0.20.0/figcraft-0.20.0-linux-x86_64.tar.gz + SHA256SUMS.txt, sha256sum -c, tar xzf -C fc (GPG skipped). Then `python3 run2.py bAll`.
## Done (wired in v2/bAll.py via BATCHES, file v2/b09_13_20.py)
- NEW: 09 (exam intro) + 13 (case study) -> match/minor (compared). Helpers exported in b09_13_20.py: editor(code,rows) [lab-editor w/ gutter+syntax: kw blue, builtin pink, str green, num gold, comment dim], term(hint,head), lab_chip, check_icon, trophy, statbox, obj_row.
- Earlier: 01,02,10,11,12,25,26,27,28,21,34,35,14-18,29 built.  Total built: 17/35.
- Roboto is wider than DIN: fix wraps with manual "\n" AND letterSpacing "-3%" on that text (ls param of tx).
## TODO (order): 19 (classic code editor; reuse editor()), 20 & 24 (summary .res/.rev-*; 20 in ModuleExamPage passed/failed? check SCREENS.md), 22/23/30/31/32 (MateriKodeLessonPage.tsx + studioLessons.ts u1l5), 03/04/05/07/08/33 (Learn/Materi), 06 (SettingsPage.tsx), then final: copy out.figcraft -> pylearn_screens.figcraft, render page png, LAYOUT.md, full REPORT.md (rows 01-35), final message in Indonesian.
## Unverified visually: 11,12,26,28,34,35 (built, not re-viewed); 15-18,29 only 50% zoom.
