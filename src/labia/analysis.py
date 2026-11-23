"""Diagnostic descriptif initial. Aucun modele Hugging Face n'est encore branche."""
from __future__ import annotations

import pandas as pd

from labia.data_io import detect_numeric_columns


def describe_data(frame: pd.DataFrame) -> dict:
    """Statistiques descriptives et signalements IQR explicites (non-IA)."""
    numeric = detect_numeric_columns(frame)
    alerts: list[dict] = []
    for column in numeric:
        series = pd.to_numeric(frame[column], errors="coerce").dropna()
        if len(series) < 4 or series.nunique() < 4:
            continue
        q1, q3 = series.quantile([0.25, 0.75])
        iqr = q3 - q1
        if iqr <= 0:
            continue
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        count = int(((series < lower) | (series > upper)).sum())
        if count:
            alerts.append({
                "variable": column,
                "points_signales": count,
                "methode": "IQR (seuil statistique, pas une IA)",
            })
    return {
        "rows": len(frame),
        "columns": len(frame.columns),
        "missing": int(frame.isna().sum().sum()),
        "numeric_columns": numeric,
        "alerts": alerts,
    }
