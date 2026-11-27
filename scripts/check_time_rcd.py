"""Vérification pédagogique SANS téléchargement de poids ni inférence.

Exécution après installation de l'extra :
    python scripts/check_time_rcd.py

Cette vérification confirme le raccordement du code officiel. Le chargement
des poids et l'analyse de données sont réservés aux étapes suivantes.
"""
from labia.integrations.time_rcd import (
    MODEL_LICENSE, MODEL_REPO, SOURCE_COMMIT, is_available,
)


def main() -> int:
    print("Première intégration : Time-RCD")
    print(f"Modèle Hugging Face : https://huggingface.co/{MODEL_REPO}")
    print(f"Licence : {MODEL_LICENSE}")
    print(f"Version source documentée : {SOURCE_COMMIT[:12]}")
    if not is_available():
        print("ÉTAT : module non installé dans cet environnement Python.")
        print("Commande : uv pip install -e '.[time-rcd]'")
        return 1
    try:
        from time_rcd import TimeRCDDetector
    except Exception as exc:
        print(f"ÉTAT : import impossible ({exc.__class__.__name__}: {exc}).")
        return 2
    print(f"ÉTAT : module importé, classe {TimeRCDDetector.__name__} disponible.")
    print("Aucun poids téléchargé. Aucune donnée analysée.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
