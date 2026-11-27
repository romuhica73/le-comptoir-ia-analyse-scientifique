"""Statistiques exploratoires, distinctes des futurs moteurs IA Hugging Face."""
from __future__ import annotations

import pandas as pd

from labia.data_io import detect_numeric_columns


def iqr_outlier_mask(series: pd.Series) -> pd.Series:
    """Détecte des observations atypiques au seuil exploratoire 1,5 × IQR."""
    numeric = pd.to_numeric(series, errors="coerce")
    valid = numeric.dropna()
    empty = pd.Series(False, index=series.index)
    if len(valid) < 8 or valid.nunique() < 4:
        return empty
    q1 = valid.quantile(0.25)
    q3 = valid.quantile(0.75)
    iqr = q3 - q1
    if iqr <= 0:
        return empty
    return (numeric.lt(q1 - 1.5 * iqr) | numeric.gt(q3 + 1.5 * iqr)).fillna(False)


def describe_data(frame: pd.DataFrame) -> dict:
    """Produit un bilan factuel, sans inférence causale ni modèle d'IA."""
    numeric_columns = detect_numeric_columns(frame)
    alerts = []
    for column in numeric_columns:
        mask = iqr_outlier_mask(frame[column])
        count = int(mask.sum())
        if count:
            values = pd.to_numeric(frame[column], errors="coerce")
            alerts.append({
                "Variable": column,
                "Points signalés": count,
                "Exemples": ", ".join(str(round(float(x), 3)) for x in values[mask].head(3)),
                "Méthode": "Seuil IQR (statistique, pas IA)",
            })
    return {
        "rows": int(len(frame)),
        "columns": int(len(frame.columns)),
        "missing": int(frame.isna().sum().sum()),
        "duplicates": int(frame.duplicated().sum()),
        "numeric_columns": numeric_columns,
        "alerts": alerts,
    }
