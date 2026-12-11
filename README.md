# PyLearn — FigCraft Prototype

Interactive UI prototype of **PyLearn**, a Duolingo-style Python learning app, built in
[FigCraft](https://github.com/storytold/figcraft). Based on the React prototype
[LilYoopug/pylearn-prototype](https://github.com/LilYoopug/pylearn-prototype).

## Files

| File | What it is |
|---|---|
| `pylearn_screens_instances_v57.figcraft` | **Working file** — the current design |
| `figcraft_screens/` | Earlier captures and the base file without components |
| `fonts/` | DIN Next Rounded + JetBrains Mono used by the designs |
| `work/` | Helper scripts for the FigCraft CLI |
| `COMPONENTS.md` | Generated inventory of components and variants |
| `HANDOFF*.md` | Session notes, newest last |

Older `.figcraft` revisions (`v20`–`v40`) are kept for reference.

## Design system

- **Theme collection** — `PyLearn Theme` with `Dark` / `Light` modes
  (bg, panel, panel2, line, text, sub, mute, dim, lock, code-*, tok-*, good/bad bg)
- **Accent collection** — `PyLearn Accent` with 10 colours
  (Merah, Oranye, Kuning, Hijau, Toska, Biru, Nila, Ungu, Merah Muda, Mawar),
  each with `accent`, `accent-d` and a soft tint
- **Components** — `PATH NODE/Tile`, `CARD/MatTopic`, `CARD/popover`, `UNIT/Level`,
  `BAR/Footer`, `INPUT/TextInput`, `BUTTON/*`, and more (see `COMPONENTS.md`)

## Screens

Onboarding (01–02), Learn (03), Material list & reader (05, 08), Exam (09–13),
Classic lesson (14–20), Studio (22–24), Settings (06), plus state variants.

## Working with it

Open the `.figcraft` file in FigCraft. Most of the interactivity is prototype-only,
so use **Play** (Ctrl+Alt+Enter) to see it.

Palette values mirror `src/index.css` from the React prototype — dark and light
tokens are kept in sync with it.
