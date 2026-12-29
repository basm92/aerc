# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Course website for the **Applied Economics Research Course (AERC): Causes and consequences of declining fertility rates** at Utrecht University (taught by Bas Machielsen). Students choose a question about fertility, collect data and write an empirical paper. Published from `gh-pages` at https://basm92.github.io/aerc/.

## Repository Structure

- `index.qmd` — Course Info: description with literature, materials, schedule (dates are set in one place, "FILL IN HERE")
- `notebooks/` — four notebooks, each with R and Python: `01_getting_data`, `02_spatial_data`, `03_regression_fixed_effects`, `04_regression_tables`
- `notebooks/_common.R`, `notebooks/_common.py` — shared figure style and colours (`col`), loaded at the top of each notebook
- `data/` — small files used by notebooks 2–4; sources and licences in `data/README.md`; `make_extracts.py` rebuilds three of them
- `references.bib`, `references.qmd` — bibliography; the References page lists every entry
- `slides/example_presentation/` — example presentation (Quarto beamer), linked as PDF; not part of the book render
- `documentation/` — project forms and planning, not on the website

## Build Commands

```bash
uv sync                                        # Python packages (.venv)
quarto render                                  # whole website, to _book/
quarto render notebooks/02_spatial_data.qmd    # one page
quarto render slides/example_presentation/example_presentation.qmd
uv run python data/make_extracts.py            # rebuild language, ethnography and country files
```

## Conventions

- **Level:** students know little econometrics. Use short sentences and simple English, explain with figures, and use no linear algebra. Each notebook has at most 5,000 words.
- **R and Python side by side:** always in `::: {.panel-tabset group="language"}` with `## R` and `## Python`. Both must give the same numbers.
- **Packages:** R: `tidyverse`, `sf`, `terra`, `exactextractr`, `fixest`, `modelsummary`. Python: `pandas`, `geopandas`, `rasterio`, `exactextract`, `pyfixest`, `maketables`. Do not add packages when these are enough.
- **Fixed effects in pyfixest:** use `country:year` for interacted fixed effects; `^` is deprecated there (R's `fixest` uses `country^year`).
- **Paths** are relative to the main folder (`execute-dir: project`).
- **References:** check every new entry against its DOI record. Only write that a paper uses a dataset if that has been confirmed.
- **Student data:** never commit grades, feedback or names of students. This repository is public.

## Technical Notes

- Pages use the knitr engine; Python runs through `reticulate`. `_environment` points it to `.venv`.
- `freeze: auto` stores results in `_freeze/` (committed). Changes in `_common.*` or `data/` do not trigger a new run: delete `_freeze/` to force it.
- In Python chunks, write `_ = ax.plot(...)` to suppress printed objects. `_common.R` clears `_` before each chunk, because reticulate would otherwise hide later output.
- Notebook 1 downloads live data from Eurostat, the World Bank, Our World in Data and Statistics Netherlands.
