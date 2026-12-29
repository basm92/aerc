# Causes and consequences of declining fertility rates

Materials for the Applied Economics Research Course (AERC) at Utrecht University.

**Website:** <https://basm92.github.io/aerc/>

| Page | Content |
|---|---|
| [Course Info](index.qmd) | Description, literature, schedule |
| [1. Getting data](notebooks/01_getting_data.qmd) | Overview of data sources, downloading data, building a panel of European regions |
| [2. Spatial data](notebooks/02_spatial_data.qmd) | Maps, combining data by location, linguistic and ethnographic data |
| [3. Regression and fixed effects](notebooks/03_regression_fixed_effects.qmd) | What fixed effects do, in pictures |
| [4. Regression tables](notebooks/04_regression_tables.qmd) | Tables with `modelsummary` and `etable`, export to Word |

All code is available in R and Python.

## For students

Download this repository (green *Code* button, then *Download ZIP*), install what is listed in [requirements.md](requirements.md), and open the folder as a project. The data are in [`data/`](data/README.md).

## For the teacher

```bash
uv sync                      # once: Python packages
quarto preview               # look at the website while editing
quarto render                # build the website in _book/
quarto publish gh-pages      # put it online
```

- Dates, time and room of the sessions are set in one place in `index.qmd`, under "FILL IN HERE".
- Results of code are stored in `_freeze/`. A page only runs its code again when its file changes. To run everything again (for example, to download new data), delete `_freeze/` first.
- References are in `references.bib`. All of them appear on the References page, also when they are not cited in the text.

The code is available under the [MIT licence](LICENSE). The data have their own licences, see [`data/README.md`](data/README.md).
