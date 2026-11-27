# Architecture de LabIA

## Objectif

Une application d'analyse locale pour **un chercheur**, pas un banc de comparaison de modèles. Une seule surface principale en trois étapes visibles : **Données → Analyse → Résultats**. Saisie via fichiers CSV, XLSX multiples ou tableau éditable ; graphique, tableau et synthèse sont les trois onglets de sortie. L'interface métier ne montre pas de comparaison de modèles.

## Couches

1. `app.py` (Streamlit) : interaction utilisateur et affichage.
2. `src/labia/data_io.py` : fichiers et typage. Aucun fichier ne doit être exécuté.
3. `src/labia/analysis.py` : diagnostic descriptif initial (IQR clairement étiqueté, non-IA).
4. `src/labia/plots.py` : visualisation.
5. `src/labia/models.py` : inventaire, à remplacer progressivement par des adaptateurs d'inférence distincts.

## Décisions

- **Python + Streamlit** : une seule pile compatible avec le socle Hugging Face / PyTorch et abordable en émission.
- **Pas de Rust + Swift dans la première saison** : surcoût d'interopérabilité et builds natifs sans bénéfice immédiat.
- **Pas d'API d'IA payante** : modèles exécutés localement quand les connecteurs seront en place.
- **Pas de comparaison de modèles** dans l'interface métier : activation par tâche et compatibilité de données.
- **Pas de diagnostic automatisé de cause biologique** : les alertes exigent une validation humaine.
- **Pas de données personnelles/sensibles** dans les démos.
- **Pas de téléchargement automatique d'IndPenSim** : poids trop important pour le socle.

## Étapes techniques futures

Créer `src/labia/adapters/` contenant un adaptateur par modèle, avec une API commune et des tests. Normaliser le schéma temporel (horodatage, variable, valeur, unité, identifiant de lot), enregistrer les métadonnées et ne déclencher un modèle que si ses préconditions sont satisfaites.

Pour TabICLv2, demander une **variable cible** et des exemples étiquetés. Pour Time-RCD/MOMENT, signal et granularité temporelle. Pour TTM, historique et horizon de prévision. La provenance et les unités restent visibles dans les résultats.

## Critères de sécurité avant usage réel

Validation des extensions et tailles, contrôles mémoire, stockage temporaire limité, traitement local isolé et gestion explicite des erreurs ; audit des dépendances tierces et des codes distants Hugging Face ; tests des cas atypiques, données manquantes et erreurs de format. Ne pas charger un checkpoint avec `trust_remote_code=True` sans audit et version épinglée.
