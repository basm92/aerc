# What do I need to install?

Choose **R or Python**. You do not need both, unless you want to build the website.

## R

Install [R](https://cran.r-project.org) (4.3 or newer) and an editor such as [Positron](https://positron.posit.co) or [RStudio](https://posit.co/download/rstudio-desktop/). Then run once:

```r
install.packages(c(
  "tidyverse",                                      # working with data, figures
  "jsonlite", "WDI", "eurostat", "countrycode",     # notebook 1: getting data
  "sf", "terra", "exactextractr", "giscoR", "patchwork",  # notebook 2: spatial data
  "fixest",                                         # notebook 3: regression
  "modelsummary", "tinytable", "flextable"          # notebook 4: tables (flextable: export to Word)
))
```

## Python

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). Open a terminal in the folder of the repository and run:

```bash
uv sync
```

This installs the right version of Python and all packages, in a folder called `.venv`. Choose this environment as the interpreter in Positron or VS Code.

## Building the website

You need [Quarto](https://quarto.org/docs/get-started/), R *and* Python as described above, and three more R packages:

```r
install.packages(c("knitr", "reticulate", "ragg"))
```

On Windows, change the line in the file `_environment` to `RETICULATE_PYTHON=.venv/Scripts/python.exe`.
