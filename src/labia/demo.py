"""Jeu de donnees de demonstration entierement synthetique."""
from __future__ import annotations

import numpy as np
import pandas as pd


def make_demo() -> pd.DataFrame:
    t = np.arange(0, 121, 2, dtype=float)
    biomass = 0.15 + 8.5 / (1 + np.exp(-(t - 54) / 12))
    oxygen = 8.3 - 0.035 * t + 0.18 * np.cos(t / 12)
    oxygen[(t >= 76) & (t <= 82)] -= 2.0
    ph = 7.0 - 0.002 * t + 0.03 * np.sin(t / 17)
    return pd.DataFrame({
        "temps_h": t,
        "biomasse_g_l": np.round(biomass, 3),
        "oxygene_mg_l": np.round(oxygen, 3),
        "pH": np.round(ph, 3),
    })
