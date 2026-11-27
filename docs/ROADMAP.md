# Plan pédagogique — 10 émissions de 40 minutes

Format : **30 minutes de pédagogie et de réalisation** + **10 minutes de découverte / détente**. Le but est d'expliquer la méthode et les choix techniques, sans présenter de résultats scientifiques avant d'avoir constitué un protocole valable.

| Épisode | Question pédagogique | Livrable montré |
|---|---|---|
| 01 · Présentation | Pourquoi analyser des données scientifiques avec de petits modèles IA ? | Projet, architecture, quatre liens Hugging Face et dépôt GitHub |
| **02 · Lundi 30/11** | Comment préparer une interface vierge, trouver le jeu IndPenSim et intégrer le code d'un premier modèle ? | Interface vide, documentation dataset, API Time-RCD importable ; **aucune inférence** |
| 03 · Intégration de données | Qu'est-ce qu'un fichier Parquet ? Comment importer IndPenSim proprement en conservant la provenance des lots ? | Sous-ensemble local, schéma documenté et unités confirmées |
| 04 · Time-RCD | Quelle différence entre code, poids et exécution ? Quels prétraitements pour une série temporelle ? | Poids Time-RCD explicitement téléchargés, première inférence CPU sur un lot de test |
| 05 · Granite TinyTimeMixer | Comment définir un horizon de prévision, sans prétendre prédire l'imprévisible ? | Prévision distincte des observations avec incertitude/limites affichées |
| 06 · MOMENT-1 Small | Comment un modèle reconstruit-il un signal temporel ? | Signal et reconstruction visualisés |
| 07 · TabICLv2 | Comment passer de séries à des tables avec une cible et des exemples étiquetés ? | Premier protocole de classification/régression, train/test séparés |
| 08 · Orchestration | Comment choisir une analyse pertinente, sans obliger le chercheur à connaître le nom des modèles ? | Routage simple et explicite selon la structure des données |
| 09 · Lecture des résultats | Comment comprendre, qualifier et exporter les observations, sans confondre anomalie et faute expérimentale ? | Tableau, graphique et note de synthèse traçable |
| 10 · Qualification | Comment garantir que le résultat est reproductible sur un ordinateur modeste ? | Tests, limites CPU/mémoire, documentation et dépôt propre |

**Prudence pédagogique :** le programme des épisodes 04–10 est indicatif, soumis aux performances réelles des modèles et aux formats des données. Si une intégration prend davantage de temps, privilégier la démonstration vérifiable plutôt que simuler un résultat.

Pour l'épisode 02 : [conducteur détaillé](EMISSION_02_INTERFACE.md), [préparation des données Hugging Face](DATASET_HF_PREPARATION.md), [premier connecteur Time-RCD](INTEGRATION_TIME_RCD.md).
