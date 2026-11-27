"""Exemples de mesures fictives. Ne provient PAS de la base officielle IndPenSim."""
from __future__ import annotations

import numpy as np
import pandas as pd


def make_demo(batch: str = "LOT-TEST-02", with_anomaly: bool = True) -> pd.DataFrame:
    """Fermentation synthétique et déterministe pour démontrer l'interface."""
    t = np.arange(0, 121, 2, dtype=float)
    biomass = 0.15 + 8.5 / (1 + np.exp(-(t - 54) / 12))
    oxygen = 8.3 - 0.035 * t + 0.18 * np.cos(t / 12)
    ph = 7.0 - 0.002 * t + 0.03 * np.sin(t / 17)
    temp = np.full_like(t, 37.0) + 0.08 * np.sin(t / 8)
    if with_anomaly:
        oxygen[t == 80] = 0.3
        ph[t == 80] = 5.1
        temp[t == 80] = 40.1
    return pd.DataFrame({
        "lot": batch,
        "temps_h": t,
        "temperature_C": np.round(temp, 3),
        "pH": np.round(ph, 3),
        "oxygene_mg_l": np.round(oxygen, 3),
        "biomasse_g_l": np.round(biomass, 3),
    })
