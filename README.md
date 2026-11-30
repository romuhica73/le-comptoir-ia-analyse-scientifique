# LabIA — Analyse scientifique locale

**Le Comptoir de l'IA · Fil rouge de 10 émissions YouTube · Prototype open source**

Une application simple pour les chercheurs, ingénieurs, étudiants et techniciens : **importer des données CSV ou Excel, les analyser localement et consulter les résultats sous forme de graphiques ou de tableaux**. Les modèles d'intelligence artificielle Hugging Face seront intégrés progressivement, sans imposer à l'utilisateur de choisir un modèle.

> **État actuel : interface UX v0.3 préparée pour l'émission 02 (écran initial vierge).** Au démarrage, l'application n'affiche aucun fichier, aucune mesure et aucun résultat. L'import CSV/Excel et la saisie manuelle sont disponibles. Le **premier connecteur Time-RCD** et son contrôle d'installation ont été préparés, mais **aucune inférence ni aucun téléchargement de poids n'est déclenché dans l'application**. Les trois autres modèles seront intégrés progressivement. Ce prototype n'est pas validé pour des décisions scientifiques ou industrielles.

## L'application que nous voulons construire

### Interface réelle — version 0.3

![LabIA au démarrage : interface vierge en trois étapes, aucun résultat préchargé](assets/interface-labia-v0.3.png)

*Capture réelle de l'application, exécutée localement dans Chrome. Aucune mesure, aucun graphique et aucun résultat ne sont préchargés.*

### Maquette initiale de référence

![Maquette de l'application LabIA : import de donnees et resultats en graphique et tableau](assets/maquette-labia.webp)

*Maquette d'intention réalisée pour l'émission. Les données et alertes visibles sont illustratives, pas des résultats scientifiques mesurés.*

**Parcours visé :** 1. Ajouter des mesures (plusieurs CSV, Excel ou saisie manuelle) → 2. Lancer l'analyse → 3. Consulter les courbes, le tableau et la synthèse → 4. Exporter les résultats.

## Démarrer dans Cursor (macOS, Windows ou Linux)

**Pré-requis : Python 3.12, Git et Cursor ou un éditeur compatible.** L'application locale fonctionne dans le navigateur ; pas besoin de GPU ni de comptes de services IA pour le socle.

1. Cloner le dépôt : `git clone https://github.com/romuhica73/le-comptoir-ia-analyse-scientifique.git`
2. Ouvrir le dossier cloné dans Cursor.
3. Créer l'environnement virtuel : `uv venv --python 3.12 .venv` (avec [uv](https://docs.astral.sh/uv/)) ou `python3.12 -m venv .venv` si Python 3.12 est déjà disponible dans le terminal.
4. Activer : `source .venv/bin/activate` (macOS/Linux) ou `.venv\Scripts\activate` (Windows PowerShell : `.venv\Scripts\Activate.ps1`)
5. Installer : `uv pip install -e ".[dev]"` (ou `python -m pip install -e ".[dev]"` si vous utilisez un environnement créé avec `venv` et `pip`).
6. Lancer : `streamlit run app.py` (ouvrir http://127.0.0.1:8501)
7. Tester : `pytest -q`

**Premier modèle (installation optionnelle, sans poids ni inférence)** : `uv pip install -e ".[time-rcd]"` puis `python scripts/check_time_rcd.py`. Ce script vérifie seulement l'import de l'API officielle. Suivre [le guide Time-RCD](docs/INTEGRATION_TIME_RCD.md).

> Premier démarrage : **l'interface est entièrement vide**. Aucun fichier ni modèle n'est chargé automatiquement. Les jeux fictifs de `data/examples/` sont réservés aux essais ultérieurs et ne proviennent pas des données officielles IndPenSim.

## Les quatre modèles retenus

| Modèle / licence du dépôt modèle | Utilité dans LabIA | Hugging Face | Code source |
|---|---|---|---|
| **Time-RCD** · Apache-2.0 | Détecter les comportements inhabituels dans des séries temporelles | [Time-RCD](https://huggingface.co/thu-sail-lab/Time-RCD) | [GitHub](https://github.com/thu-sail-lab/Time-RCD) |
| **IBM Granite TinyTimeMixer (TTM)** · Apache-2.0 | Anticiper l'évolution de mesures successives | [TinyTimeMixer](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2) | [GitHub](https://github.com/ibm-granite/granite-tsfm) |
| **MOMENT-1 Small** · MIT | Reconstruire et analyser des signaux temporels | [MOMENT](https://huggingface.co/AutonLab/MOMENT-1-small) | [GitHub](https://github.com/moment-timeseries-foundation-model/moment) |
| **TabICLv2** · BSD-3-Clause | Prédire une valeur ou une classe à partir de tableaux étiquetés | [TabICL / TabICLv2](https://huggingface.co/jingang/TabICL) | [GitHub](https://github.com/soda-inria/tabicl) |

Ces modèles ont des tâches différentes. **LabIA ne sera pas un comparateur de modèles** : le moteur choisira progressivement une analyse pertinente en fonction des données et des objectifs. Il n'exécutera pas systématiquement les quatre modèles.

Les licences indiquées correspondent aux informations publiées sur Hugging Face. Avant toute redistribution de poids ou de dépendances, revérifier les conditions applicables. **Aucun poids de modèle n'est inclus dans ce dépôt.**

## Jeu de données pédagogique : IndPenSim

[Golden Batch Sentinel Data (Hugging Face)](https://huggingface.co/datasets/foundation-models/golden-batch-sentinel-data) : données de **simulation** de fermentation industrielle, section **IndPenSim**. Le dépôt indique **100 lots**, dont **90 normaux et 10 défectueux**, **37 variables de procédé** et une résolution de 0,2 h ; licence déclarée **CC BY 4.0**.

Le jeu de données complet est volumineux (environ 1,2 Go pour la compilation). Il **n'est ni téléchargé automatiquement ni intégré à GitHub**. Nous préparerons un extrait reproductible dans un épisode futur, avec l'attribution adéquate. Ne pas confondre ce benchmark avec des mesures biologiques réelles.

## Architecture choisie

- **Python** pour importer, nettoyer, analyser et orchestrer les modèles Hugging Face/PyTorch.
- **Streamlit** pour une interface simple, sans frontend séparé.
- **Pandas + OpenPyXL** pour CSV / Excel ; **Plotly** pour les graphiques.
- **Pytest** pour les tests reproductibles.
- **Rust et SwiftUI non retenus en v0.1** : leur ajout compliquerait les tutoriels ; une application native reste envisageable plus tard.

```text
.
├── app.py                   # Interface unique
├── src/labia/
│   ├── data_io.py           # CSV / Excel / fichiers multiples
│   ├── analysis.py          # Diagnostic statistique de référence
│   ├── plots.py             # Courbes interactives
│   ├── demo.py              # Exemple synthétique, non chargé au démarrage
│   ├── integrations/
│   │   └── time_rcd.py      # Premier connecteur, sans inférence automatique
│   └── models.py            # Références aux 4 modèles retenus
├── tests/                   # Vérifications automatiques
├── data/examples/           # Mini-jeux de données fictifs
├── assets/                  # Maquette de référence
├── docs/                    # Programme et décisions techniques
├── scripts/                 # Vérifications, dont check_time_rcd.py
├── .streamlit/              # Configuration locale
└── .vscode/                 # Réglages compatibles avec Cursor
```

## Les dix émissions

| Émission | Résultat attendu |
|---|---|
| 01 | Présenter le projet, la maquette, les modèles et préparer Cursor/GitHub |
| 02 | Comprendre l'interface vierge et le dataset Hugging Face ; installer et vérifier l'API Time-RCD sans télécharger les poids |
| 03 | Préparer et importer un extrait scientifique IndPenSim ; inspecter son schéma et ses unités |
| 04 | Charger explicitement les poids Time-RCD ; préparer une série conforme et lancer une première inférence contrôlée |
| 05 | Ajouter les prévisions Granite TinyTimeMixer |
| 06 | Explorer la reconstruction et l'analyse avec MOMENT-1 Small |
| 07 | Introduire TabICLv2 sur un problème tabulaire étiqueté |
| 08 | Orchestrer les analyses compatibles sans exposer la complexité des modèles |
| 09 | Présenter les résultats, les limites, les faux positifs et l'export |
| 10 | Tester les performances CPU et publier une version reproductible |

La progression et les critères d'acceptation figurent dans [docs/ROADMAP.md](docs/ROADMAP.md). Pour l'émission du lundi 7 décembre 2026, suivre le [conducteur pédagogique](docs/EMISSION_02_INTERFACE.md), la [méthode future d'import IndPenSim](docs/DATASET_HF_PREPARATION.md), le [tutoriel de raccordement Time-RCD](docs/INTEGRATION_TIME_RCD.md) et la [recette UX](docs/UX_ACCEPTANCE.md).

## Confidentialité et limites

- Les données chargées sont traitées **dans le processus local** de l'application. Streamlit ne constitue pas à lui seul un cloisonnement de sécurité : éviter les données sensibles tant que la politique de sécurité n'est pas validée.
- Les modèles Hugging Face peuvent nécessiter **un téléchargement initial depuis Internet** et posséder leurs propres dépendances ; aucune exécution distante n'est prévue par l'architecture cible.
- L'import CSV/Excel est limité à **50 Mo par fichier** par défaut ; le chargement de grands classeurs peut consommer beaucoup de mémoire.
- Les signaux IQR sont des **alertes statistiques exploratoires**, pas un diagnostic scientifique.
- Les résultats futurs de modèles doivent documenter unités, prétraitements, version du modèle et limites de validité.

## Licence

Le code original de LabIA est distribué sous licence **MIT** (voir [LICENSE](LICENSE)). Les droits sur les modèles, les données et les bibliothèques restent régis par leurs licences propres.

**Fil rouge public :** [Le Comptoir de l'IA](https://www.youtube.com/@RomainBourbon_studio).
