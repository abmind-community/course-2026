# ABMind course 2026

Slides for the 2026 ABMind beginner course on agent-based modelling. They are built with [Quarto](https://quarto.org) revealjs and use the [MPG revealjs template](https://github.com/SongshGeoLab/mpg-revealjs-template) (`_quarto.yml`, `mpg.scss`, `title-slide.html`, `assets/`).

## Lecture 01: Why Agent-Based Modelling?

The content follows chapters 1 and 2 of *Python for Agent-Based Modeling* (py4abm). The history modules take over and extend the ABMind 2025 lecture 03 (from the Ising model to the Schelling model).

The deck is **modular**. Each part is a separate, self-contained file in `lecture_01/sections/`, and an assembler file pulls them in with `{{< include >}}`:

| Assembler | Length | Modules |
|---|---|---|
| `lecture_01/index.qmd` | ~91 min | all |
| `lecture_01/index-60.qmd` | ~60 min | core only |
| `lecture_01/index-45.qmd` | ~47 min | 00, 01, 03, 04, 06, 08 |

Shared front matter (title, author, default agenda flags) lives in `lecture_01/_metadata.yml`. To build a custom length, copy an assembler, delete include lines, and switch off the matching `agenda:` flags (`why`, `genealogy`, `workflow`). The table below is the single list of modules and minutes.

| Module | Status | Min | Content |
|---|---|---|---|
| `00_title` | core | 2 | agenda |
| `01_game_schelling` | core | 12 | **Game 1**: students play Schelling agents; emergence |
| `02_why_math_struggles` | core | 7 | 40 years of Schelling proofs; agent; "grow it" |
| `02b_ising_history` | optional | 6 | Ising → Onsager → Yang → Duminil-Copin; Ising ↔ Schelling |
| `03_four_hallmarks` | core | 10 | heterogeneity, local interaction, feedback, emergence |
| `03b_game_threshold` | optional | 6 | **Game 2**: Granovetter threshold cascade |
| `04_when_to_use` | core | 8 | method comparison, decision tree, problem types, roles |
| `04b_showcases` | optional | 4 | Artificial Anasazi, Lim et al. 2007, sociohydrodynamics 2025 |
| `05_genealogy` | optional | 9 | three roots of ABM, timeline 1940s → LLM agents, CHANS |
| `06_four_elements` | core | 11 | agent, environment, rules, emergence |
| `06b_exercise_highstreet` | optional | 6 | **Pair exercise**: high-street decline |
| `07_workflow_odd` | core | 6 | 7-stage workflow, V/C/V, ODD |
| `08_wrapup` | core | 4 | takeaways, tools, homework |
| `99_references` | core | – | bibliography |

The game kit with facilitator notes and printable cards is in `lecture_01/handout/game_cards.qmd`.

## Build

```bash
quarto preview lecture_01/index.qmd     # live preview
quarto render                           # all decks + handout into _site/
```

Section dividers only need `## Title {.section-slide}`; `filters/section-slide.lua` adds the MPG background.

Asset paths such as `/assets/...` are root-relative. Open the decks through `quarto preview` or another web server, not by double-clicking the HTML file.

Speaker notes are on every slide (press `S`). The chalkboard is on `C`.

## Assets

`scripts/sync_assets.py` copies the figures into `lecture_01/img/` (downscaling large rasters to 1600 px and re-encoding photos as JPEG) and the book's `.bib` files into `references/`:

- book figures from `../py4abm`
- images from the 2025 course (`abmind-community/course-2025`, lecture 03)
- selected paper figures extracted from the 2024 and 2025 PowerPoint decks

The copied files are committed, so the decks build without those sources.

```bash
uv run --with pillow python scripts/sync_assets.py --book ../py4abm \
  --course2025 /path/to/course-2025 \
  --pptx2024 /path/to/L1_ABM_introduction.pptx \
  --pptx2025 /path/to/Agent-based-Modelling-Introduction-for-Complete-Beginners.pptx
```

## References

- `references/01_why_abm.bib` and `references/02_abm_elements.bib` are synced from py4abm by the script above; fix them in the book, not here.
- `references/history.bib` adds the history, showcase and game references (DOIs checked against Crossref).
