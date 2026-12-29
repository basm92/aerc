# Shared look of all figures (loaded silently at the top of each notebook)
suppressPackageStartupMessages({
  library(tidyverse)
})
col <- list(blue = "#257de0", orange = "#f47230", aqua = "#00b894",
            ink = "#191919", grey = "#666666", light = "#c9c9c9", mid = "#efefef",
            seq_low = "#cce3fd", seq_high = "#0e3d7e", red = "#ec4647")
theme_set(
  theme_minimal(base_size = 12) +
    theme(panel.grid.minor = element_blank(),
          panel.grid.major = element_line(colour = "#e8e8e8", linewidth = 0.3),
          plot.title = element_text(face = "bold", size = 12.5),
          plot.title.position = "plot",
          plot.subtitle = element_text(colour = "#666666", size = 10.5),
          axis.title = element_text(colour = "#666666", size = 10.5),
          strip.text = element_text(face = "bold", hjust = 0),
          legend.position = "top", legend.justification = "left")
)
knitr::opts_chunk$set(fig.width = 7.2, fig.height = 4.2, dpi = 160, fig.retina = 1,
                      out.width = "100%")
options(digits = 4, width = 120)
# sharper images with exact colours, for R chunks only (Python draws its own)
knitr::opts_hooks$set(fig.width = function(options) {
  if (options$engine == "R") options$dev <- "ragg_png"
  # reticulate prints the variable `_` as "the last result", so a leftover `_ = ...` from
  # an earlier chunk would hide the output of this one
  if (options$engine == "python" && reticulate::py_available())
    reticulate::py_run_string("globals().pop('_', None)")
  options
})
