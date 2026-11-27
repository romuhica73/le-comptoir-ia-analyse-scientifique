# Conducteur de l'émission du lundi 30 novembre 2026

**Sujet :** transformer un fichier de mesures en graphique et premier diagnostic, en direct dans Cursor.

## Objectif de la démonstration

Le spectateur voit une vraie interface qui fonctionne : trois étapes côte à côte, **Importer → Analyser → Résultats**. L'utilisateur ne choisit pas de modèle IA : il dépose des fichiers et observe les mesures. Les quatre connecteurs Hugging Face sont explicitement prévus pour la suite, mais **non actifs** lundi.

**Matériel :** Mac, Cursor, un terminal, Python 3.12, environnement `.venv` installé sur le SSD. Pas de compte cloud nécessaire.

## Prérequis avant le tournage

1. Dans Cursor, ouvrir `/Volumes/Workspace-SSD/IA/le-comptoir-ia-analyse-scientifique`.
2. Dans le terminal Cursor : `source .venv/bin/activate`.
3. Lancer `pytest -q`.
4. Puis `streamlit run app.py` ; ouvrir l'adresse affichée (normalement http://localhost:8501).
5. Les deux fichiers fictifs sont sous `data/examples/` :
   - `lot_fermentation_temoin.csv` (sans perturbation injectée)
   - `lot_fermentation_perturbe.xlsx` (perturbation injectée à t=80 h)
6. Vérifier la connexion à l'écran partagé et augmenter le zoom navigateur au besoin.

## Démonstration à l'antenne : 30 minutes

| Temps | Action visible | Explication |
|---|---|---|
| 0–4 min | Montrer l'écran unique | Trois étapes, pas de menus complexes, pas de comparateur de modèles |
| 4–9 min | Charger le CSV témoin | D'où viennent les mesures ? Qu'est-ce qu'une colonne, un temps et une unité ? |
| 9–13 min | Changer l'axe X et les variables | Le graphique est une lecture visuelle, pas encore une analyse d'IA |
| 13–18 min | Importer **deux fichiers**, CSV puis XLSX | Chaque fichier garde sa provenance, on sélectionne le lot à examiner |
| 18–23 min | Afficher le lot perturbé et cliquer « Lancer l'analyse » | Marques rouges : seuil IQR exploratoire ; interpréter avec prudence |
| 23–27 min | Passer sur les onglets Tableau puis Synthèse | Mesures manquantes, alertes, export CSV |
| 27–30 min | Passer en saisie manuelle, modifier un point | Recalcul, changement d'échelle, conclusion et prochain épisode |

## Deux phrases à dire explicitement

> « Le logiciel fonctionne déjà localement ; aujourd'hui nous travaillons la lecture et la qualité des données. Dans les prochaines émissions, nous raccorderons les modèles Hugging Face. »

> « Les mesures que vous voyez sont entièrement fictives. Les alertes actuelles proviennent d'une règle statistique, pas encore des quatre modèles IA. »

## Ne pas promettre

- Pas de vrai IndPenSim exécuté dans cette émission : ce jeu de données doit être préparé séparément, avec sa provenance et son attribution.
- Pas de sécurité certifiée ni de validation scientifique des résultats.
- Pas de prédictions IA aujourd'hui.
- Pas de comparaison des modèles : le produit final rend des services au chercheur, les modèles sont des outils internes.

## Critères GO à vérifier avant l'enregistrement

- [ ] CSV importé sans perte de ligne
- [ ] XLSX importé sans perte de ligne
- [ ] Import multiple : distinction des fichiers conservée
- [ ] Saisie manuelle : une ligne peut être éditée
- [ ] Graphique et tableau visibles
- [ ] Le clic « Lancer l'analyse » produit un bilan statistique
- [ ] Le CSV des mesures peut être téléchargé
- [ ] Une nouvelle importation invalide les anciens résultats
- [ ] La machine et le navigateur restent fluides

Pour revenir à la branche stable, ne pas fusionner cette branche avant sa revue visuelle.
