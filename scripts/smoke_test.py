"""Verification rapide avant la premiere emission."""
from labia.analysis import describe_data
from labia.demo import make_demo


if __name__ == "__main__":
    df = make_demo()
    result = describe_data(df)
    print("LabIA OK:", result["rows"], "lignes,",
          result["columns"], "colonnes,",
          len(result["alerts"]), "alertes statistiques.")
