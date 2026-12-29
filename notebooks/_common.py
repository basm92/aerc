# Shared look of all figures (loaded silently at the top of each notebook)
import warnings
warnings.filterwarnings("ignore")
import matplotlib
matplotlib.use("agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

col = dict(blue="#257de0", orange="#f47230", aqua="#00b894", ink="#191919",
           grey="#666666", light="#c9c9c9", mid="#efefef",
           seq_low="#cce3fd", seq_high="#0e3d7e", red="#ec4647")
plt.rcParams.update({
    "figure.figsize": (7.2, 4.2), "figure.dpi": 160, "savefig.dpi": 160,
    "figure.constrained_layout.use": True,
    "font.size": 10.5, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.labelcolor": "#666666",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.spines.bottom": False,
    "axes.grid": True, "grid.color": "#e8e8e8", "grid.linewidth": 0.6,
    "axes.axisbelow": True, "xtick.color": "#666666", "ytick.color": "#666666",
    "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False,
})
pd.set_option("display.width", 100, "display.max_columns", 12)

# Only needed because these pages run Python from R (knitr + reticulate).
# maketables stores `_repr_html_` as a plain function on the table, which reticulate
# does not recognise, so tables would be printed as raw text. In Jupyter, Positron or
# VS Code you do not need this.
import functools
import types
import maketables
import pyfixest


def _printable(make_table):
    @functools.wraps(make_table)
    def wrapper(*args, **kwargs):
        table = make_table(*args, **kwargs)
        html = getattr(table, "__dict__", {}).get("_repr_html_")
        if html is not None and not isinstance(html, types.MethodType):
            table._repr_html_ = types.MethodType(lambda self: html(), table)
        return table
    return wrapper


pyfixest.etable = _printable(pyfixest.etable)
maketables.MTable.make = _printable(maketables.MTable.make)
