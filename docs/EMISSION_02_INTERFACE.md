# Le Comptoir de l'IA — épisode du lundi 30 novembre 2026

## Sujet et promesse

**« Comment prépare-t-on une application scientifique qui utilisera des modèles Hugging Face ? »**

L'émission est **pédagogique et orientée intégration**, pas une démonstration de résultats. L'application LabIA ouvre sur un **espace vierge de toute mesure**, sans fichier, exemple, graphique ni analyse automatique.

À la fin, le spectateur doit avoir compris :
1. le rôle de LabIA et la place des modèles dans son architecture ;
2. ce qu'est un *dataset* Hugging Face et comment nous importerons IndPenSim plus tard ;
3. la différence entre le code d'un modèle, ses poids et son exécution ;
4. comment intégrer et vérifier une première bibliothèque IA, Time-RCD, sans encore interpréter de résultats.

## 30 minutes à l'écran

| Minute | Ce que l'on montre | Le message pédagogique |
|---|---|---|
| 00–04 | Le défi scientifique de la série | Un chercheur importe du CSV/Excel, analyse, lit un graphique ou un tableau. Il ne choisit pas les moteurs IA. |
| 04–09 | **LabIA ouvert et vide** | Trois étapes visibles : Importer, Analyser, Résultats. Pas de données ni de résultat préchargé. Cursor, Python et Streamlit. |
| 09–15 | [Fiche Hugging Face du jeu IndPenSim](https://huggingface.co/datasets/foundation-models/golden-batch-sentinel-data) | Hugging Face héberge un dépôt de données, pas notre propre base SQL. 100 lots simulés, 37 variables, fichiers Parquet et licence CC BY 4.0. |
| 15–19 | Les 4 liens dans [README.md](../README.md) | Time-RCD : anomalies ; Granite TTM : prévisions ; MOMENT : signaux ; TabICLv2 : prédiction tabulaire. Pas de classement entre eux. |
| 19–26 | GitHub du [premier modèle](https://github.com/thu-sail-lab/Time-RCD), l'API `TimeRCDDetector`, `pyproject.toml`, le connecteur LabIA | Lire la documentation officielle, identifier le langage, la licence, les dépendances et la version précise avant d'installer. |
| 26–30 | Terminal Cursor et script de vérification | Installer l'extra optionnel, vérifier `import TimeRCDDetector`. Aucun poids téléchargé, aucune inférence, aucune donnée inventée. |

**10 minutes suivantes :** la séquence détente habituelle de l'émission.

## Démonstration à l'écran (lundi)

### A — Présenter l'interface vierge

Dans Cursor, dossier du projet :

```bash
cd /Volumes/Workspace-SSD/IA/le-comptoir-ia-analyse-scientifique
source .venv/bin/activate
streamlit run app.py
```

Ouvrir http://localhost:8501. Vérifier : aucune mesure, aucun graphique et aucun résultat. Les boutons d'analyse sont inactifs tant que les données ne sont pas chargées.

**À expliquer :** Streamlit produit la fenêtre, Pandas lira les tableaux et Plotly affichera les courbes. Les modèles Hugging Face arriveront derrière une interface logicielle, pour éviter de les exposer directement au chercheur.

### B — Décrire la future intégration d'IndPenSim

Ouvrir la [fiche Hugging Face du dépôt de données](https://huggingface.co/datasets/foundation-models/golden-batch-sentinel-data) puis regarder les fichiers :

- `indpensim/batches.parquet` : séries temporelles de lots simulés.
- `indpensim/statistics.parquet` : statistiques et étiquettes de défaut.

**Ne pas télécharger la base à l'antenne** pour cet épisode. Expliquer le plan de lecture et les précautions : format Parquet, volumétrie, identifiant de lot, chronologie, unités et rôle des étiquettes. La commande préparatoire est documentée dans [DATASET_HF_PREPARATION.md](DATASET_HF_PREPARATION.md).

### C — Première intégration : Time-RCD

Voir [INTEGRATION_TIME_RCD.md](INTEGRATION_TIME_RCD.md).

Dans le terminal Cursor (avec `.venv` activé) :

```bash
# L'extra optionnel récupère uniquement le code et ses dépendances.
uv pip install -e ".[time-rcd]"

# Vérifie la présence de l'API officielle sans charger le modèle.
python scripts/check_time_rcd.py
```

Puis ouvrir `src/labia/integrations/time_rcd.py` et expliquer les éléments suivants : `MODEL_REPO`, `is_available()` et `load_detector(..., allow_download=False)`.

Les poids ne sont chargés qu'avec `TimeRCDDetector.from_pretrained()`, **qui n'est pas appelé lors de ce contrôle**. Le modèle ne traite donc encore aucune donnée.

## Ce qu'il ne faut pas montrer comme acquis

- Aucun modèle ne produit de scores dans l'application.
- Aucune « anomalie détectée par IA » n'a été validée.
- La base IndPenSim n'est ni chargée ni stockée par l'application aujourd'hui.
- Un modèle installé ne signifie pas un modèle qualifié, ni un moteur prêt pour la production.

## Ce que l'on pourra dire en conclusion

« Aujourd'hui, nous avons construit un espace de travail vide et préparé la connexion technique à notre premier modèle Hugging Face. Nous avons aussi identifié le jeu de données scientifique qui servira à nos expériences. La prochaine étape consistera à importer de vraies données de simulation, vérifier leur structure et seulement ensuite demander au modèle de les analyser. »

## Avant de lancer OBS / l'enregistrement

- [ ] Cursor ouvert sur le projet ; terminal dans le bon environnement Python.
- [ ] `pytest -q` passe ; `python scripts/check_time_rcd.py` confirme l'import.
- [ ] L'interface charge vide et les actions d'analyse sont désactivées.
- [ ] Onglets Hugging Face ouverts : dataset, Time-RCD, Granite TTM, MOMENT, TabICLv2.
- [ ] Le README et le script d'intégration sont visibles dans Cursor.
- [ ] Pas de données privées ni de secrets montrés à l'écran.
- [ ] Si le téléchargement de code prend du temps : montrer la commande préparée et sa vérification déjà passée, sans prétendre une installation qui ne s'est pas produite.
