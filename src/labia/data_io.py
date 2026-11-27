"""Lecture locale de fichiers scientifiques CSV/XLSX et normalisation prudente."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pandas as pd

SOURCE_COLUMN = "fichier_source"
SUPPORTED_SUFFIXES = {".csv", ".xlsx"}


def _normalize_columns(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy()
    result.columns = [str(column).strip() for column in result.columns]
    result = result.dropna(axis=0, how="all").dropna(axis=1, how="all")
    if result.columns.duplicated().any():
        raise ValueError("Le fichier contient des colonnes portant le même nom.")
    for name in result.select_dtypes(include=["object", "string"]).columns:
        values = result[name]
        # Ne convertir en nombres que si toutes les valeurs renseignées sont numériques.
        # Ainsi les identifiants de lot et les colonnes texte restent inchangés.
        nonblank = values.dropna().astype(str).str.strip()
        if nonblank.empty or name.lower() in {"lot", "batch", "id", "sample_id"}:
            continue
        cleaned = nonblank.str.replace(" ", "", regex=False).str.replace(",", ".", regex=False)
        numeric = pd.to_numeric(cleaned, errors="coerce")
        if numeric.notna().all():
            result[name] = pd.to_numeric(
                values.astype("string").str.strip().str.replace(" ", "", regex=False)
                      .str.replace(",", ".", regex=False),
                errors="coerce",
            )
    return result


def load_file(filename: str, raw: bytes) -> pd.DataFrame:
    """Charge un fichier CSV ou .xlsx (première feuille pour un classeur)."""
    suffix = Path(filename).suffix.lower()
    if suffix not in SUPPORTED_SUFFIXES:
        raise ValueError(f"Format non pris en charge : {suffix or 'inconnu'}")
    if not raw:
        raise ValueError(f"Le fichier {filename} est vide.")
    try:
        if suffix == ".csv":
            try:
                # Détecte tabulation, point-virgule et virgule ; gère les décimales FR.
                frame = pd.read_csv(BytesIO(raw), sep=None, engine="python",
                                    decimal=",", encoding="utf-8-sig")
            except UnicodeDecodeError:
                frame = pd.read_csv(BytesIO(raw), sep=None, engine="python",
                                    decimal=",", encoding="latin-1")
        else:
            frame = pd.read_excel(BytesIO(raw), engine="openpyxl", sheet_name=0)
    except Exception as exc:
        raise ValueError(f"Impossible de lire {filename} : {exc}") from exc
    frame = _normalize_columns(frame)
    if frame.empty:
        raise ValueError(f"Le fichier {filename} ne contient aucune ligne exploitable.")
    return frame


def combine_files(files: list[tuple[str, bytes]]) -> pd.DataFrame:
    """Concatène les fichiers et ajoute leur provenance sans jointure implicite."""
    if not files:
        raise ValueError("Aucun fichier fourni.")
    if len(files) > 20:
        raise ValueError("Import limité à 20 fichiers par session.")
    frames = []
    for filename, raw in files:
        frame = load_file(filename, raw)
        if SOURCE_COLUMN in frame.columns:
            raise ValueError(f"Colonne réservée « {SOURCE_COLUMN} » dans {filename}.")
        frame.insert(0, SOURCE_COLUMN, filename)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True, sort=False)


def detect_numeric_columns(frame: pd.DataFrame) -> list[str]:
    """Renvoie les colonnes numériques avec au moins une valeur mesurée."""
    return [
        str(column) for column in frame.select_dtypes(include="number").columns
        if frame[column].notna().any()
    ]
