# LabIA — critères d'acceptation de l'espace de travail

**Préparation pour l'émission du lundi 7 décembre 2026.**

## Objectif produit

Une interface unique pour un chercheur. Il choisit des fichiers CSV/Excel ou saisit des mesures, lance l'analyse puis peut consulter un graphique, un tableau ou une synthèse. **L'utilisateur n'a pas à comparer ni choisir les modèles Hugging Face.**

## Principes UX

- Trois étapes clairement identifiées : **Importer → Préparer → Résultats**.
- Au démarrage, aucune donnée, aucune courbe et aucun résultat artificiel.
- Les commandes qui nécessitent des données sont désactivées tant que les données ne sont pas présentes.
- Les états vides indiquent l'action à effectuer pour poursuivre.
- Les modèles Hugging Face sont documentés, mais pas annoncés comme exécutés dans l'interface.
- Les alertes actuelles proviennent d'une **règle statistique IQR**, jamais présentée comme une IA.
- Graphiques et tableaux ne s'affichent qu'à la demande, après import ou analyse.
- L'analyse est effectuée sur le poste qui exécute Streamlit, sans service d'inférence distant.
- Les valeurs des fichiers ne sont pas interprétées comme des affirmations scientifiques.
- Les interfaces destinées à l'antenne sont utilisables en 1600 × 1000 et 1280 × 850.

## Contrôles fonctionnels

| Contrôle | Attendu |
|---|---|
| Ouverture de LabIA | Aucun fichier, aucun indicateur calculé ; bouton « Lancer l'analyse » désactivé |
| Saisie manuelle | Tableau vide avec colonnes numériques de départ et possibilité d'ajouter des lignes |
| Import CSV | Colonnes et lignes reconnues, séparateurs et décimales françaises supportés |
| Import Excel .xlsx | Première feuille lue sans exécuter de macros |
| Import multiple | Conservation du nom de chaque source et choix d'un fichier / lot |
| Choix des variables | L'utilisateur choisit l'axe des X et les séries numériques |
| Lancement | Diagnostic IQR explicite, sans téléchargement ni inférence Hugging Face |
| Résultats | Courbe Plotly interactive, tableau exportable et synthèse des alertes |
| Changement de fichier | Aucune réutilisation d'un rapport relatif à des données différentes |
| Tests | Pytest, Streamlit AppTest et parcours Chrome à exécuter avant l'enregistrement |

## État de la préparation

- Les tests automatisés valident l'import des formats, la détection IQR, l'état initial et la présence du connecteur Time-RCD.
- Le navigateur Chrome headless a confirmé l'import simultané d'un CSV et d'un Excel, puis le lancement d'une analyse et le rendu effectif du graphique Plotly.
- Un parcours en largeur réduite a permis de vérifier l'affichage du tableau de saisie manuelle vide.
- Une capture de l'état vierge est fournie dans `assets/interface-labia-v0.3.png`.

La validation scientifique des inférences Time-RCD n'appartient **pas** à cette étape : ses poids ne sont pas chargés et aucun score n'est produit dans l'application.

## Instructions pour l'enregistrement

1. Ouvrir dans Cursor le dépôt présent sur `/Volumes/Workspace-SSD/IA/le-comptoir-ia-analyse-scientifique`.
2. Dans le terminal intégré : `source .venv/bin/activate`, puis `pytest -q`.
3. Lancer `streamlit run app.py` et ouvrir `http://127.0.0.1:8501`.
4. Laisser l'écran vierge pendant la présentation de l'interface.
5. Ouvrir dans Cursor les documents `docs/EMISSION_02_INTERFACE.md`, `docs/DATASET_HF_PREPARATION.md` et `docs/INTEGRATION_TIME_RCD.md`.
6. Terminer l'émission par `python scripts/check_time_rcd.py` (installation du code démontrée, pas de poids ni d'inférence).

Ne pas présenter les exemples synthétiques comme des données IndPenSim.
