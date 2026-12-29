"""Makes the small files on language and ethnography used in notebook 2.

Run from the main folder of the repository:  uv run python data/make_extracts.py
Sources and licences are described in data/README.md.
"""
import io
import time
import zipfile

import geopandas as gpd
import pandas as pd
import requests


def download(url):
    for attempt in range(4):  # servers are sometimes busy: wait and try again
        response = requests.get(url, timeout=60)
        if response.ok:
            return response.content
        time.sleep(5)
    response.raise_for_status()


# 1. Fertility transition and linguistic distance in European regions --------------------
#    Spolaore and Wacziarg (2022), replication package, CC BY 4.0
package = zipfile.ZipFile(io.BytesIO(download(
    "https://zenodo.org/api/records/5123362/files/3%20replication%20package.zip/content")))
columns = {
    "country": "country", "area_name": "region", "longitude": "lon", "latitude": "lat",
    "ling1": "language", "fert_trans": "transition",
    "lingdistance_645": "distance_french",  # labelled "Linguistic distances to SEINE" (Paris)
}
regions = pd.read_stata(
    io.BytesIO(package.read("3 replication package/fertility_regions_data.dta")),
    columns=list(columns), convert_categoricals=False,
).rename(columns=columns)
regions = (regions.drop_duplicates(["country", "region"])   # one row per region
           .dropna(subset=["transition", "distance_french"])
           .sort_values(["country", "region"]))
regions["region"] = regions["region"].str.title()
regions = regions.astype({"transition": int, "distance_french": int}).round({"lon": 3, "lat": 3})
regions.to_csv("data/fertility_transition_regions.csv", index=False)

# 2. Ethnographic Atlas, D-PLACE version 3.3, CC BY-NC 4.0 ------------------------------
base = "https://raw.githubusercontent.com/D-PLACE/dplace-dataset-ea/v3.3/cldf/"
societies = pd.read_csv(io.BytesIO(download(base + "societies.csv")))
values = pd.read_csv(io.BytesIO(download(base + "data.csv")), low_memory=False)
variables = {"EA039": "plough", "EA043": "descent", "EA009": "marriage", "EA006": "marriage_payment"}
values = (values[values["Var_ID"].isin(variables)]
          .dropna(subset=["Value"]).drop_duplicates(["Soc_ID", "Var_ID"])
          .pivot(index="Soc_ID", columns="Var_ID", values="Value").rename(columns=variables))
atlas = societies.merge(values, left_on="ID", right_index=True, how="left").rename(
    columns={"ID": "id", "Name": "society", "Longitude": "lon", "Latitude": "lat",
             "Glottocode": "glottocode", "main_focal_year": "year"})
atlas["year"] = atlas["year"].astype("Int64")
atlas[["id", "society", "lon", "lat", "glottocode", "year", *variables.values()]].to_csv(
    "data/ethnographic_atlas.csv", index=False)

# 3. Countries (GISCO) with the total fertility rate in 2023 (World Bank, CC BY 4.0) -----
world = gpd.read_file("https://gisco-services.ec.europa.eu/distribution/v2/countries/"
                      "geojson/CNTR_RG_20M_2024_4326.geojson")
tfr = requests.get("https://api.worldbank.org/v2/country/all/indicator/SP.DYN.TFRT.IN"
                   "?format=json&date=2023&per_page=400", timeout=60).json()[1]
tfr = pd.DataFrame({"iso3": [r["countryiso3code"] for r in tfr], "tfr": [r["value"] for r in tfr]})
world = (world.rename(columns={"ISO3_CODE": "iso3", "NAME_ENGL": "country"})
         [["iso3", "country", "geometry"]]
         .merge(tfr[tfr["iso3"] != ""], on="iso3", how="left"))
world.to_file("data/world_countries.gpkg", driver="GPKG")

print(len(regions), "regions;", len(atlas), "societies;", len(world), "countries,",
      world["tfr"].notna().sum(), "with a TFR")
