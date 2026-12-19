import sys
from pathlib import Path

import geopandas as gpd
import matplotlib
import pandas as pd
import pyogrio
import pyproj
import requests
import shapely
from pyproj import CRS

print("Entorn de treball preparat!")
for nom, mod in [
    ("GeoPandas", gpd),
    ("Shapely", shapely),
    ("Pandas", pd),
    ("Matplotlib", matplotlib),
    ("pyogrio", pyogrio),
    ("pyproj", pyproj),
    ("Requests", requests),
]:
    print(f"{nom}: {mod.__version__}")

# PROJ ha de llegir les seves dades de l'entorn actiu, no d'una altra instal·lació
dir_proj = Path(pyproj.datadir.get_data_dir()).resolve()
print("Dades PROJ:", dir_proj)
if Path(sys.prefix).resolve() not in dir_proj.parents:
    print("AVÍS: PROJ apunta fora de l'entorn actiu. Revisa PROJ_LIB i PROJ_DATA.")

# Els dos sistemes de referència del projecte
CRS.from_user_input("EPSG:4326")
CRS.from_user_input("EPSG:25831")
print("CRS resolts correctament")