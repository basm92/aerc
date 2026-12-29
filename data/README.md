# Data used in the notebooks

Small files, so that notebooks 2 to 4 also work without internet. Notebook 1 shows how to download the original data. Please cite the original source, not this repository.

| File | Content | Source | Licence |
|---|---|---|---|
| `nuts2_panel.csv` | 239 EU regions (NUTS-2, 2024 version), 2000–2024: total fertility rate (`tfr`), mean age of mothers at birth (`age_birth`), GDP per inhabitant in PPS (`gdp_pps`), % of women aged 25–64 with higher education (`tertiary_f`), employment rate of women aged 25–64 (`emp_f`), unemployment rate (`unemp`), inhabitants per km² (`density`) | Eurostat tables demo_r_find2, nama_10r_2gdp, edat_lfse_04, lfst_r_lfe2emprt, lfst_r_lfu3rt, demo_r_d3dens. Downloaded December 2026 | [Eurostat reuse policy](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) |
| `nuts2_2024.gpkg` | Borders of the same regions (EPSG:3035) | Eurostat GISCO. © EuroGeographics for the administrative boundaries | [GISCO conditions](https://ec.europa.eu/eurostat/web/gisco/geodata) |
| `nl_nuts3.gpkg` | 40 Dutch NUTS-3 regions with the total fertility rate in 2024 | Eurostat demo_r_find3 and GISCO. © EuroGeographics for the administrative boundaries | As above |
| `nl_population_2020.tif` | Population of the Netherlands per pixel (about 1 km²), 2020 | WorldPop, [doi:10.5258/SOTON/WP00670](https://doi.org/10.5258/SOTON/WP00670) | [WorldPop licence](https://hub.worldpop.org/data/licence.txt) |
| `fertility_transition_regions.csv` | 857 historical European regions: start of the fertility decline (`transition`) and linguistic distance to Paris (`distance_french`) | Spolaore and Wacziarg, [doi:10.5281/zenodo.5123362](https://doi.org/10.5281/zenodo.5123362) | CC BY 4.0 |
| `ethnographic_atlas.csv` | 1,291 societies: plough use, descent, marriage | Murdock et al., Ethnographic Atlas, from D-PLACE version 3.3, [doi:10.5281/zenodo.17984267](https://doi.org/10.5281/zenodo.17984267) | CC BY-NC 4.0 (no commercial use) |
| `world_countries.gpkg` | Country borders with the total fertility rate in 2023 | GISCO, © EuroGeographics for the administrative boundaries; World Bank, World Development Indicators (SP.DYN.TFRT.IN) | GISCO conditions; CC BY 4.0 |

The last three files are selections from the original data, made with `make_extracts.py`.
