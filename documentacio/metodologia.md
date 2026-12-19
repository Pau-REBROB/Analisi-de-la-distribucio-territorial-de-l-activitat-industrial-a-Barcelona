# Metodologia (esborrany)

> Document en construcció. Recull les decisions preses fins ara; les fases 2 a 4 s'hi afegiran a mesura que es desenvolupin.

## 1. Àmbit d'estudi
- 36 municipis de l'Àrea Metropolitana de Barcelona.
- Sistema de referència de treball: **EPSG:25831** (ETRS89 / UTM 31N).

## 2. Fonts de dades
| Font                              | Ús                                | Accés                                 |
|---                                |---                                |---                                    |
| Cadastre INSPIRE (*Buildings*)    | Edificis: geometria i atributs    | Catàleg ATOM provincial de Barcelona  |
| ICGC, divisions administratives   | Límits municipals per validar     | Servei REST ArcGIS (`MapServer/12`)   |

## 3. Enllaç entre l'AMB i el catàleg del Cadastre
- El catàleg utilitza codis propis del Cadastre, que no coincideixen amb l'INE en la majoria de municipis. L'enllaç es fa pel nom normalitzat (sense accents ni majúscules).
- Excepció: Sant Vicenç dels Horts, perquè el títol del catàleg no conté la «Ç». S'assigna manualment.
- Taula de correspondència: `correspondencia_codis_municipals.csv` (a la mateixa carpeta).

## 4. Validacions fetes (Fase 1.2)
- Disponibilitat i validesa dels ZIP i GML de cada municipi.
- Comparació de l'extensió del catàleg amb el límit municipal de l'ICGC.
- Comprovació espacial edifici-municipi: 206 edificis no intersecten el municipi assignat pel Cadastre. Es concentren a Badalona (80), Santa Coloma de Gramenet (70) i Sant Adrià de Besòs (20). La causa no s'ha pogut determinar; es mantenen les dades originals sense modificar.

## 5. Processament i anàlisi (Fases 2 i 3)
Pendent.

## 6. Limitacions conegudes
- El Cadastre registra l'ús declarat, que pot no coincidir amb l'activitat real.
- Les incidències d'assignació municipal (apartat 4) no s'han corregit.