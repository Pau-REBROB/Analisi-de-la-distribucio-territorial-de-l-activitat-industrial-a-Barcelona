# 1. Objectius del projecte
## Objectiu principal
Desenvolupar un flux de treball automatitzat que permeti analitzar i comparar la distribució espacial de l'activitat industrial a l'Àrea Metropolitana de Barcelona (AMB).

## Preguntes que volem respondre:
1. Com es distribueix territorialment l'activitat industrial?
2. Quins sectors concentren més edificis industrials?
3. La distribució canvia si mesurem el nombre d'edificis o la superfície construïda?
4. Quines zones presenten una concentració industrial especialment elevada?

Això ens permetrà treballar amb dues variables complementàries: nombre d'edificis i superfície construïda.

## Objectius d'aprenentatge
- Aprendre a treballar amb dades vectorials mitjançant GeoPandas.
- Manipular, filtrar i transformar dades geogràfiques amb Python.
- Realitzar operacions d'anàlisi espacial.
- Automatitzar processos que anteriorment fèiem amb QGIS/PyQGIS.
- Generar resultats cartogràfics i estadístics.
- Documentar i publicar un projecte reproduïble a GitHub.

# 2. Eines i tecnologies
Eina - Funció
Python - Llenguatge principal
VS Code - Entorn de desenvolupament
Google Colab / Jupyter Notebook - Entorn d'exploració i anàlisi
GeoPandas - Manipulació de dades geogràfiques
Shapely - Operacions geomètriques
Pandas - Tractament de dades tabulars
Matplotlib - Gràfics i visualitzacions
QGIS - Revisió i cartografia final
Git / GitHub - Control de versions i publicació

# 3. Dades de partida
La font principal de dades serà el Cadastre INSPIRE, del qual s'obtindran les
geometries i els atributs dels edificis.

Les dades es complementaran amb informació territorial i administrativa de l'AMB.

Dades - Utilització
Edificis del cadastre - Unitat d'anàlisi
Classificació d'edificis - Identificar els industrials
Límits de barris - Anàlisi territorial
Límits de districtes - Context administratiu
Graella hexagonal - Anàlisi de concentració

Es treballarà principalment amb GeoPackage (.gpkg), perquè és un format pràctic i interoperable.

## Adquisició de les dades cadastrals
La descàrrega de les dades del Cadastre INSPIRE es basa en el catàleg ATOM provincial.

El procés inicial consisteix a:
1. Consultar el catàleg ATOM del Cadastre.
2. Localitzar el catàleg provincial de Barcelona.
3. Extreure les referències dels conjunts de dades municipals d'edificis (*Buildings*).
4. Construir un fitxer CSV amb el nom del municipi, l'adreça de descàrrega i el tipus de contingut.

Aquest catàleg permetrà identificar i seleccionar posteriorment les dades 
corresponents als municipis de l'àmbit d'estudi.

# 4. Desenvolupament del projecte
El projecte es divideix en quatre fases.

## FASE 1.1. Preparació de l'entorn i exploració de dades
 - Crear un entorn virtual Python.
 - Instal·lar les llibreries necessàries.
 - Connectar VS Code amb l'entorn.

Resultat: entorn preparat correctament.

## FASE 1.2. Adquisició de les dades
 - Consultar i interpretar el catàleg ATOM del Cadastre.
 - Extreure el catàleg provincial de Barcelona.
 - Delimitar l'àmbit d'estudi als municipis de l'AMB. 
 - Validar les referències i els conjunts de dades municipals.

Resultat: catàleg provincial de dades cadastrals i conjunt de referències municipals
de l'àmbit d'estudi.

### Arxius
#### Notebook 01 - Adquisició del catàleg provincial
`notebooks/01_adquisicio_dades_cataleg_provincial.ipynb`

Extracció de les entrades del catàleg ATOM provincial de Barcelona i generació del fitxer `cataleg_provincial_barcelona.csv`.

#### Notebook 02 - Àmbit d'estudi i validació
`notebooks/02_ambit_estudi_i_validacio.ipynb`

Construcció del conjunt de municipis de l'AMB, localització de les entrades corresponents al catàleg provincial i comprovació de la disponibilitat i coherència de les dades.

## FASE 2. Processament i anàlisi espacial
 - Seleccionar els edificis industrials.
 - Comprovar i tractar geometries.
 - Calcular superfície construïda.
 - Assignar edificis als barris.
 - Intersectar amb la graella hexagonal.
 - Calcular nombre d'edificis i superfície industrial per unitat territorial.

Resultat: GeoPackage amb les capes i variables d'anàlisi.

# FASE 3. Anàlisi i visualització
 - Comparar concentració per nombre d'edificis i superfície.
 - Identificar les zones més destacades.
 - Calcular estadístiques descriptives.
 - Elaborar dues o tres visualitzacions.
 - Preparar la cartografia final amb QGIS.

Resultat: resultats estadístics i cartogràfics.

# FASE 4. Automatització i publicació
 - Organitzar el codi en scripts reutilitzables.
 - Permetre executar el procés de principi a fi.
 - Preparar el README.
 - Documentar les fonts, metodologia i limitacions.
 - Publicar el repositori a GitHub.

Resultat: projecte reproduïble i presentable en un portafolis.

# 5. Estructura del repositori
El projecte s'estructura en les següents carpetes:

dades/: dades originals i processades.

notebooks/

scripts/: codi i processos d'anàlisi.

projectes_qgis/: projectes de treball de QGIS.

resultats/: mapes i figures generats.

documentacio/: metodologia i documentació tècnica.

- `dades/originals/`: dades obtingudes directament de les fonts originals.
- `dades/processades/`: dades transformades i preparades per a l'anàlisi.
- `notebooks/`: notebooks de Python per a l'adquisició, el processament i l'anàlisi.
- `scripts/`: codi i processos d'anàlisi reutilitzables.
- `projectes_qgis/`: projectes de treball de QGIS.
- `resultats/`: mapes, figures i resultats generats.
- `documentacio/`: metodologia i documentació tècnica.

Les dades originals i processades es conservaran localment; No s'incorporaran necessàriament al repositori, especialment quan siguin voluminoses o es puguin regenerar.

## Instal·lació de l'entorn
El projecte necessita Python 3.12 i les llibreries definides a `environment.yml`.

```bash
conda env create -f environment.yml
conda activate projecte_industrial
python scripts/00_comprovar_entorn.py
```

L'script de comprovació mostra les versions instal·lades i avisa si la llibreria de projeccions (PROJ) apunta fora de l'entorn actiu, un problema habitual quan hi ha una altra instal·lació geoespacial al sistema (per exemple, PostgreSQL/PostGIS).

Si l'entorn ja existeix i has afegit llibreries al fitxer:

```bash
conda env update -f environment.yml --prune
```

Per executar els notebooks a VS Code, selecciona el kernel `projecte_industrial`. A Google Colab no cal fer res: les llibreries ja hi són instal·lades.

## Execució dels notebooks (Google Colab o local)
Els notebooks detecten l'entorn i fan servir les rutes adequades:

- **En local** (VS Code/Jupyter): llegeixen i escriuen directament a `dades/originals/` i `dades/processades/`. Es poden executar des de l'arrel del projecte o des de `notebooks/`.
- **A Google Colab**: treballen a `/content` i, en acabar, baixen els fitxers generats a l'ordinador.

Flux de dades entre notebooks:

1. El notebook 01 genera `cataleg_provincial_barcelona.csv` (a `dades/originals/`). A Colab cal moure'l manualment des de la carpeta de descàrregues fins a `dades/originals/` (o tornar-lo a pujar al notebook 02).
2. El notebook 02 el llegeix, localitza i valida els 36 municipis de l'AMB, descarrega els edificis i genera `edificis_amb.gpkg` (a `dades/processades/`).

## Resolució de problemes

### `CRSError: ... no database context specified`
Aquest error també pot arribar com a «PROJ no llegeix les dades de l'entorn actiu», que és el missatge que mostra el notebook 02.

**Causa.** PROJ (la llibreria de sistemes de coordenades que fan servir `pyproj` i `geopandas`) llegeix les seves dades de la variable d'entorn `PROJ_LIB`. Si el sistema té aquesta variable apuntant a una altra instal·lació (per exemple, la de PostgreSQL/PostGIS), PROJ fa servir una base de dades incompatible i falla. Passa quan el kernel del notebook s'inicia sense l'entorn conda activat.

**Comprovació.** En una cel·la del notebook:

```python
import os, pyproj
print(os.environ.get("PROJ_LIB"))
print(pyproj.datadir.get_data_dir())
```

Les dues rutes han d'estar dins de l'entorn (a Windows, `...\envs\projecte_industrial\Library\share\proj`). Si apunten a una altra instal·lació, és aquest problema.

**Solució ràpida.** Tanca VS Code i obre'l des d'una consola amb l'entorn activat:

```bash
conda activate projecte_industrial
code .
```

**Solució permanent: un kernel propi.** Així el notebook funciona independentment de com s'obri VS Code.

1. Registra el kernel amb l'entorn activat:

   ```bash
   python -m ipykernel install --user --name projecte_industrial_proj --display-name "Python (projecte_industrial, PROJ fix)"
   ```

2. Busca la seva carpeta amb `jupyter kernelspec list` i obre el fitxer `kernel.json` que hi ha a dins. Afegeix un bloc `"env"` amb la ruta de PROJ de l'entorn. Per obtenir-la, executa `python -c "import sys; print(sys.prefix)"` i afegeix `\Library\share\proj`:

   ```json
   "env": {
     "PROJ_LIB": "<ruta de l'entorn>\\Library\\share\\proj",
     "PROJ_DATA": "<ruta de l'entorn>\\Library\\share\\proj"
   },
   ```

   Les barres inverses han d'anar dobles (`\\`) i el bloc va entre `"argv"` i `"display_name"`.

3. Selecciona el kernel *Python (projecte_industrial, PROJ fix)* al notebook.

El `kernel.json` és una configuració local de cada ordinador: no forma part del repositori.

## Codis municipals
El catàleg del Cadastre no fa servir els codis INE sinó els seus propis codis de municipi: només coincideixen en 9 dels 36 municipis de l'AMB (per exemple, Barcelona és 08019 a l'INE i 08900 al Cadastre). Per això l'enllaç entre l'AMB i el catàleg es fa pel **nom normalitzat** i no pel codi.

La taula de correspondència entre els tres sistemes de codis (INE, Cadastre i ICGC) és a `documentacio/correspondencia_codis_municipals.csv`.

# 6. Documents i resultats finals
El projecte haurà de tenir quatre elements:

`README.md` : Presentació, objectius, dades i instruccions d'execució

`metodologia.md` : Procés d'anàlisi, decisions i limitacions

Scripts Python : Codi reproduïble i organitzat

Cartografia final : 2–3 mapes o visualitzacions de resultats

També conservarem el GeoPackage resultant, però no necessàriament pujarem totes les dades originals al repositori: dependrà de les condicions de reutilització i del volum.

# 7. Estat del projecte
En desenvolupament.

# 7. Estat del projecte
En desenvolupament.

- FASE 1.1. Preparació de l'entorn i exploració de dades. **CHECK**
- FASE 1.2. Adquisició de les dades. **CHECK**
  - Extracció del catàleg provincial del Cadastre INSPIRE. **CHECK**
  - Àmbit d'estudi (36 municipis de l'AMB) i validació amb l'ICGC. **CHECK**
  - Descàrrega dels edificis i generació d'`edificis_amb.gpkg`. **CHECK**
- FASE 2. Processament i anàlisi espacial. Pendent.
- FASE 3. Anàlisi i visualització. Pendent.
- FASE 4. Automatització i publicació. Pendent.

# 8. Autoria
Projecte personal de creixement professional.