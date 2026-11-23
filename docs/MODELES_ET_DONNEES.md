# Modèles et jeu de données — références officielles

Documentation vérifiée en novembre 2026. Les URLs ne garantissent pas la compatibilité de leurs versions futures.

## Time-RCD — anomalies temporelles
- Modèle : https://huggingface.co/thu-sail-lab/Time-RCD
- Source : https://github.com/thu-sail-lab/Time-RCD
- Licence du checkpoint publié : Apache-2.0
- API officielle recommandée : `TimeRCDDetector` de `time_rcd`.
- Sortie : score d'anomalie par pas de temps ; aucune interprétation causale automatique.
- Risque de sécurité : certaines méthodes Transformers exigent `trust_remote_code=True`. Favoriser l'API officielle et auditer les versions.

## IBM Granite TinyTimeMixer (TTM) — prévision
- Modèle : https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2
- Source : https://github.com/ibm-granite/granite-tsfm
- Licence : Apache-2.0.
- Sortie : prévisions, pour un horizon défini ; n'est pas un détecteur d'anomalies natif.

## MOMENT-1 Small — reconstruction / représentations
- Modèle : https://huggingface.co/AutonLab/MOMENT-1-small
- Source : https://github.com/moment-timeseries-foundation-model/moment
- Licence : MIT.
- Tâches : reconstruction, classification selon entraînement, représentation et tâches temporelles.
- Points à tester : normalisation, fenêtres, coût mémoire CPU.

## TabICLv2 — données tabulaires supervisées
- Modèle : https://huggingface.co/jingang/TabICL
- Source : https://github.com/soda-inria/tabicl
- Licence : BSD-3-Clause.
- Il faut des exemples étiquetés et une cible de classification ou régression.
- Ne pas promettre une détection automatique d'anomalies sur tout tableau.

## IndPenSim
- Jeu de données : https://huggingface.co/datasets/foundation-models/golden-batch-sentinel-data
- Section : `indpensim` (simulation de fermentation de pénicilline).
- 100 lots, dont 10 défectueux ; 37 variables de procédé ; résolution de 0,2 h.
- Licence indiquée : CC BY 4.0, attribution de l'origine nécessaire.
- Taille complète du dépôt : environ 1,21 Go, téléchargement hors socle.
- **Attention :** `src/labia/demo.py` produit uniquement des données synthétiques inspirées des grandeurs scientifiques ; elles ne sont pas prélevées dans IndPenSim.
