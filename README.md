# Reconnaître le type d'attaque dans le trafic d'un réseau IoT (RT-IoT2022)

Mini-projet du module Machine Learning, ENSAO GI4, 2026/2027.

**Binôme :** Mohamed Lahri et Rafik Hadef

**Problématique :** à partir des statistiques d'un flux réseau, peut-on reconnaître automatiquement le type de trafic ou d'attaque, y compris pour les attaques rares ?

**Résultat :** un Random Forest optimisé atteint un F1 macro de 0,945 sur le test (11 classes, 3 657 flux jamais vus).

## Contenu
| Fichier | Rôle |
|---|---|
| `1_EDA_complet.ipynb` | Analyse exploratoire |
| `2_Preprocessing.ipynb` | Doublons, séparation, pipeline de prétraitement |
| `3_Modelisation.ipynb` | Comparaison, optimisation, évaluation finale |
| `Rapport.pdf` | Rapport du projet |
| `app/app.py` | Application de démonstration (Streamlit) |
| `figures/` | Graphiques produits par les notebooks |

## Données
RT-IoT2022, UCI Machine Learning Repository, licence CC BY 4.0 : https://archive.ics.uci.edu/dataset/942/rt-iot2022

Placer `rt-iot2022.zip` dans `data/` sans le décompresser.

## Exécution
Sous Windows (PowerShell), avec Python 3.12 ou 3.13 :
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m jupyter notebook
```
Exécuter les trois notebooks dans l'ordre. Le troisième dure environ 15 minutes.

Lancer ensuite l'application :
```
.venv\Scripts\python -m streamlit run app/app.py
```
