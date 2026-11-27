"""Premier connecteur IA : Time-RCD (code intégré, poids non préchargés).

Ne charge aucun modèle en important ce fichier. Le téléchargement des poids
nécessite un accord explicite (allow_download=True). L'exécution scientifique
sur IndPenSim sera préparée dans l'émission suivante.
"""
from __future__ import annotations

from importlib.util import find_spec
from typing import Literal

MODEL_REPO = "thu-sail-lab/Time-RCD"
SOURCE_REPO = "https://github.com/thu-sail-lab/Time-RCD"
SOURCE_COMMIT = "b031773e323bc0e6c9dcd8c9119b800ec4d70f8c"
MODEL_LICENSE = "Apache-2.0"


def is_available() -> bool:
    """L'API du modèle est-elle installée dans l'interpréteur actuel ?"""
    return find_spec("time_rcd") is not None


def load_detector(
    variant: Literal["uni", "multi"] = "uni",
    *,
    allow_download: bool = False,
    device: str = "cpu",
):
    """Prépare un détecteur, en privilégiant le cache local.

    Attention : même avec un code installé, il faut disposer des poids.
    Par défaut, on ne contacte pas Hugging Face et on échoue clairement si
    les poids ne sont pas dans le cache. Aucune inférence n'est déclenchée ici.
    """
    if variant not in ("uni", "multi"):
        raise ValueError("La variante doit être « uni » ou « multi ».")
    if not is_available():
        raise RuntimeError(
            "Le paquet Time-RCD est absent. Installer l'extra optionnel "
            "du projet : uv pip install -e '.[time-rcd]'"
        )
    from time_rcd import TimeRCDDetector  # import différé

    return TimeRCDDetector.from_pretrained(
        repo_id=MODEL_REPO,
        variant=variant,
        local_files_only=not allow_download,
        device=device,
    )
