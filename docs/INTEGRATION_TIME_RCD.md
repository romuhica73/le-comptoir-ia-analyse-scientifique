# Intégrer le premier modèle Hugging Face : Time-RCD

**Objectif de l'émission : installer et raccorder le code ; PAS inférer sur des données.**

## 1. Identifier précisément le modèle

- Hugging Face : https://huggingface.co/thu-sail-lab/Time-RCD
- Implémentation officielle : https://github.com/thu-sail-lab/Time-RCD
- Tutoriel officiel : https://github.com/thu-sail-lab/Time-RCD/blob/main/Tutorial.md
- Licence du modèle : Apache-2.0
- Version du code sélectionnée pour notre intégration : commit `b031773e323bc0e6c9dcd8c9119b800ec4d70f8c` ; la dépendance est épinglée à ce commit.
- Le code officiel recommande Python 3.10, mais indique la prise en charge de Python 3.12. LabIA utilise Python 3.12.

**Mission :** un modèle de fondation préentraîné attribuant un score d'anomalie à chaque instant d'une série temporelle. *Zero-shot* signifie sans réentraînement spécifique sur la nouvelle série, pas « sans entraînement initial ».

## 2. Distinguer les trois étages de l'intégration

| Étape | Ce qui se passe | Dans l'épisode |
|---|---|---|
| Code du modèle | Installation du paquet `time_rcd` et de ses dépendances, dont PyTorch | OUI |
| Poids du modèle | Téléchargement d'un checkpoint `.pth` depuis Hugging Face, si nécessaire | NON |
| Inférence | Transformation des mesures temporelles en score d'anomalie | NON |

Le chargement des checkpoints se fait lors d'un appel **explicite** à `TimeRCDDetector.from_pretrained()`. Installer ou importer la classe n'entraîne pas ce chargement.

## 3. Commandes à montrer dans le terminal Cursor

À la racine du dépôt :

```bash
source .venv/bin/activate
python --version

# Installer l'extra officiel, épinglé par pyproject.toml.
uv pip install -e ".[time-rcd]"

# Vérifier seulement que le connecteur peut accéder à TimeRCDDetector.
python scripts/check_time_rcd.py

# Contrôler que les tests d'interface n'ont pas régressé.
pytest -q
```

Le script `scripts/check_time_rcd.py` affiche le nom du modèle, sa licence et le statut de l'import. **Il n'appelle jamais `from_pretrained()` ou `predict()`.**

## 4. Notre premier adaptateur

Fichier `src/labia/integrations/time_rcd.py`.

```python
from labia.integrations.time_rcd import is_available

print(is_available())  # True si le code est bien installé
```

Pour l'émission suivante, l'adaptateur expose une fonction différée :

```python
# Ne pas exécuter lors de l'épisode d'introduction.
from labia.integrations.time_rcd import load_detector
detector = load_detector("uni", allow_download=False, device="cpu")
# Si aucun checkpoint n'est en cache, la fonction échoue proprement.
```

Quand nous déciderons de télécharger les poids, il faudra passer explicitement `allow_download=True` ou fournir un fichier checkpoint local vérifié. Nous n'avons pas encore relié cet adaptateur au bouton « Lancer l'analyse » de l'interface.

## 5. Format d'entrée requis lors d'une future inférence

- Série univariée : tableau NumPy `(T,)`.
- Série multivariée : tableau NumPy `(T, C)` (plusieurs canaux).
- Les lignes doivent respecter l'ordre chronologique.
- Les horodatages et identifiants de lots ne sont **pas** des canaux numériques à fournir au modèle.
- Les mesures doivent être typées, contrôlées et nettoyées selon le protocole scientifique.

L'API du modèle doit être appelée dans un futur connecteur d'analyse explicite, pas automatiquement à l'ouverture du navigateur.

## 6. Précautions

Installer du code open source revient à exécuter du code tiers. Auditer le dépôt et figer les versions. Un checkpoint PyTorch `.pth` peut entraîner des risques liés au chargement ; ne pas utiliser de poids d'origine inconnue. Une sortie `0..1` est un **score du modèle**, pas une probabilité validée d'erreur biologique.

L'API officielle ne fournit pas de seuil universel d'anomalie. Il faudra le déterminer et le valider sur des données appropriées lors d'une autre émission.
