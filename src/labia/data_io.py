"""Chargement local de CSV, Excel et de tableaux saisis manuellement."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pandas as pd


def load_file(filename: str, raw: bytes) -> pd.DataFrame:
    """Accepte un CSV ou XLSX, sans communiquer les donnees a un service distant."""
    suffix = Path(filename).suffix.lower()
    if suffix == ".csv":
        # Sep=None gere souvent les delimiteurs ',' et ';' des exports francais.
        try:
            frame = pd.read_csv(BytesIO(raw), sep=None, engine="python")
        except UnicodeDecodeError:
            frame = pd.read_csv(BytesIO(raw), sep=None, engine="python", encoding="latin-1")
    elif suffix == ".xlsx":
        frame = pd.read_excel(BytesIO(raw), engine="openpyxl")
    else:
        raise ValueError(f"Format non pris en charge : {suffix or 'inconnu'}")
    if frame.empty:
        raise ValueError(f"Le fichier {filename} ne contient aucune ligne exploitable.")
    frame.columns = [str(c).strip() for c in frame.columns]
    return frame


def combine_files(files: list[tuple[str, bytes]]) -> pd.DataFrame:
    """Rassemble plusieurs fichiers, conserve leur provenance et leurs colonnes."""
    if not files:
        raise ValueError("Aucun fichier fourni.")
    frames = []
    for filename, raw in files:
        frame = load_file(filename, raw)
        frame.insert(0, "fichier_source", filename)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True, sort=False)


def detect_numeric_columns(frame: pd.DataFrame) -> list[str]:
    """Renvoie uniquement les colonnes numeriques utilisables en analyse."""
    return [
        column for column in frame.select_dtypes(include="number").columns
        if frame[column].notna().any() and frame[column].nunique(dropna=True) > 0
    ]
