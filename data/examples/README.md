# Jeux de test pour l'émission

Les fichiers `lot_fermentation_temoin.csv` et `lot_fermentation_perturbe.xlsx` sont **entièrement synthétiques et déterministes**. Ils sont générés par :

```bash
python scripts/prepare_demo_files.py
```

Ils contiennent 61 mesures espacées de 2 heures pour deux lots fictifs de fermentation. Le deuxième lot comporte une perturbation artificielle à 80 h dans les mesures de pH, température et oxygène dissous. Les valeurs sont choisies uniquement pour illustrer l'interface et l'interprétation d'un signal.

**Important :** ces deux fichiers ne proviennent pas du jeu officiel IndPenSim et ne doivent pas être présentés comme des résultats expérimentaux ou un benchmark de modèles.

Le dataset officiel IndPenSim, ses liens et sa licence sont mentionnés dans `docs/MODELES_ET_DONNEES.md`. Aucun lot de données scientifiques confidentielles n'est intégré au dépôt.
