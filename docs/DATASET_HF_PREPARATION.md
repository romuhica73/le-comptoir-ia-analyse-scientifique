# Import futur du jeu de données IndPenSim depuis Hugging Face

## 1. Comprendre la source

- Dépôt : https://huggingface.co/datasets/foundation-models/golden-batch-sentinel-data
- Documentation : fiche du dépôt et section IndPenSim
- Origine : simulation industrielle de fermentation de pénicilline ; les mesures ne sont pas de véritables enregistrements d'un laboratoire.
- 100 lots, 90 normaux et 10 présentant des défauts simulés ; 37 variables de procédé (d'après la fiche).
- Licence déclarée : **CC BY 4.0**, attribution des auteurs et des publications originales nécessaire.

Un **dataset Hugging Face n'est pas une base relationnelle installée** dans LabIA. C'est un jeu de fichiers conservé dans un dépôt public, que nous pourrons récupérer, comprendre, puis utiliser en lecture locale.

## 2. Fichiers documentés par le dépôt

- `indpensim/batches.parquet` : mesures successives par lot.
- `indpensim/statistics.parquet` : statistiques par lot et étiquettes de défaut.

Le dépôt complet annonce environ **1,21 Go** et inclut aussi d'autres benchmarks. Nous éviterons donc `load_dataset` sur l'ensemble du dépôt pendant les démonstrations initiales.

## 3. Méthode d'import prévue pour une prochaine émission (NE PAS lancer lundi)

```bash
# Dans le terminal Cursor, seulement lorsqu'on décide d'importer la base :
uv pip install huggingface_hub pyarrow
```

```python
import pandas as pd
from huggingface_hub import hf_hub_download

fichier = hf_hub_download(
    repo_id="foundation-models/golden-batch-sentinel-data",
    filename="indpensim/batches.parquet",
    repo_type="dataset",
)
table = pd.read_parquet(fichier)
print(table.shape, table.columns.tolist())
```

Attention : `hf_hub_download()` récupère **tout le fichier Parquet désigné** et peut demander de l'espace disque. Il n'effectue pas un streaming de quelques lignes. Avant cette étape, contrôler la taille exacte du fichier sur Hugging Face et l'espace du SSD.

## 4. Contrôles scientifiques prévus

1. Vérifier le schéma effectivement téléchargé (identifiants de lot, index de temps, colonnes et unités), sans deviner le nom des colonnes.
2. Trier les mesures chronologiquement, sans confondre temps expérimental et index de tableau.
3. Distinguer signaux de procédé, variables cibles et étiquettes de défaut pour éviter toute fuite de cible.
4. Mettre de côté certains lots pour la validation ; ne pas choisir un seuil d'anomalie à partir du holdout final.
5. Conserver la provenance et la citation du jeu original.
6. Préparer un sous-ensemble reproductible et attribué, plutôt que publier une copie non maîtrisée du corpus complet.

Les fichiers scientifiques téléchargés ne seront pas placés dans GitHub : `data/raw/` est ignoré par Git. Aucune mesure n'est préchargée dans LabIA.
