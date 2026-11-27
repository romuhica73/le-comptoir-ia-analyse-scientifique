"""Courbes scientifiques avec repères des points statistiquement atypiques."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from labia.analysis import iqr_outlier_mask


def line_chart(
    frame: pd.DataFrame,
    x_axis: str,
    y_columns: list[str],
    normalize: bool = False,
    show_outliers: bool = False,
) -> go.Figure:
    """Trace les mesures observées sans inventer des prévisions."""
    fig = go.Figure()
    colors = ("#2765D7", "#08A4A0", "#F2994A", "#7056C7", "#DD547C", "#619C4A")
    for idx, column in enumerate(y_columns):
        original = pd.to_numeric(frame[column], errors="coerce")
        plotted = original
        if normalize:
            deviation = original.std()
            plotted = ((original - original.mean()) / deviation
                       if pd.notna(deviation) and deviation > 0 else original * 0.0)
        color = colors[idx % len(colors)]
        fig.add_trace(go.Scatter(
            x=frame[x_axis], y=plotted, mode="lines+markers",
            name=column, line={"color": color, "width": 2.4},
            marker={"size": 4}, connectgaps=False,
            hovertemplate="%{x}<br>%{y:.3f}<extra>" + column + "</extra>",
        ))
        if show_outliers:
            anomalous = iqr_outlier_mask(original)
            if anomalous.any():
                fig.add_trace(go.Scatter(
                    x=frame.loc[anomalous, x_axis],
                    y=plotted.loc[anomalous],
                    mode="markers",
                    name="Points atypiques · " + column,
                    marker={"color": "#E44949", "symbol": "circle-open",
                            "size": 13, "line": {"width": 3}},
                    hovertemplate="%{x}<br>%{y:.3f}<extra>Seuil IQR · " + column + "</extra>",
                ))
    fig.update_layout(
        xaxis_title=x_axis.replace("_", " "),
        yaxis_title="Valeur normalisée (z-score)" if normalize else "Mesure",
        height=425,
        template="plotly_white",
        hovermode="x unified",
        legend={"orientation": "h", "y": -0.22, "x": 0.0},
        margin={"l": 8, "r": 8, "t": 24, "b": 54},
        paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF",
        font={"color": "#243950"},
    )
    fig.update_xaxes(showgrid=True, gridcolor="#EDF2F8", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EDF2F8", zeroline=False)
    return fig
