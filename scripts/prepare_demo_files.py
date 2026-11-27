"""Crée deux petits fichiers fictifs pour démonstration vidéo (aucune donnée réelle)."""
from pathlib import Path

from labia.demo import make_demo

EXAMPLES = Path(__file__).resolve().parents[1] / "data" / "examples"


def main() -> None:
    EXAMPLES.mkdir(parents=True, exist_ok=True)
    reference = make_demo("LOT-TEST-01", with_anomaly=False)
    disturbed = make_demo("LOT-TEST-02", with_anomaly=True)
    csv_path = EXAMPLES / "lot_fermentation_temoin.csv"
    excel_path = EXAMPLES / "lot_fermentation_perturbe.xlsx"
    reference.to_csv(csv_path, index=False)
    disturbed.to_excel(excel_path, index=False)
    print(f"Créé : {csv_path.name} — {len(reference)} mesures fictives")
    print(f"Créé : {excel_path.name} — {len(disturbed)} mesures fictives")


if __name__ == "__main__":
    main()
