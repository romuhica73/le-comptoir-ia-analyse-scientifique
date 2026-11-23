"""Graphiques simples et interactifs pour les resultats scientifiques."""
from __future__ import annotations

import pandas as pd
import plotly.express as px


def line_chart(frame: pd.DataFrame, x_axis: str, y_columns: list[str], normalize: bool = False):
    display = frame.copy()
    if normalize:
        for col in y_columns:
            x = pd.to_numeric(display[col], errors="coerce")
            sigma = x.std()
            display[col] = (x - x.mean()) / sigma if pd.notna(sigma) and sigma > 0 else 0.0
    long = display.melt(id_vars=[x_axis], value_vars=y_columns, var_name="Variable", value_name="Valeur")
    fig = px.line(long, x=x_axis, y="Valeur", color="Variable", title="Evolution des mesures")
    fig.update_layout(legend_title_text="", hovermode="x unified", height=440, margin=dict(l=12, r=12, b=12, t=54))
    return fig
