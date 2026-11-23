"""LabIA — interface locale simple, concue pour le fil rouge du Comptoir de l'IA.

V0.1 : import CSV/XLSX, saisie manuelle, graphiques, statistiques et alertes IQR.
Les quatre modeles Hugging Face sont references, pas encore executes.
"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from labia.analysis import describe_data
from labia.data_io import combine_files, detect_numeric_columns
from labia.demo import make_demo
from labia.models import MODELS
from labia.plots import line_chart


def reset_report() -> None:
    st.session_state.pop('report', None)


st.set_page_config(page_title="LabIA | Le Comptoir de l'IA", page_icon="🧪", layout="wide")
st.markdown(
    """
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1460px;}
[data-testid="stSidebar"] {background-color: #0F2742;}
[data-testid="stSidebar"] * {color: #F5F9FF !important;}
h1, h2, h3 {color: #12283F;}
div[data-testid="stMetric"] {padding: 1rem; background:#F2F7FC; border-radius: 12px;}
</style>
""",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("LabIA")
    st.caption("Le Comptoir de l'IA · laboratoire scientifique")
    st.markdown("---")
    st.markdown("**Étapes**")
    st.markdown("1. Charger des données")
    st.markdown("2. Lancer l'analyse")
    st.markdown("3. Lire les résultats")
    st.markdown("---")
    st.caption("Version 0.1 · local · code open source")
    with st.expander("Les 4 modèles prévus"):
        for model in MODELS:
            st.markdown(f"**{model.name}** — {model.role}")
        st.caption("Connecteurs non encore activés : aucun modèle n'est exécuté dans cette version.")

st.title("Analyse de données expérimentales")
st.caption("Importez plusieurs CSV/Excel ou saisissez vos mesures, puis explorez les graphiques et les résultats.")

left, right = st.columns([1, 2], gap="large")

with left:
    st.subheader("1 · Vos données")
    entry_mode = st.radio(
        "Comment souhaitez-vous travailler ?",
        ("Exemple IndPenSim fictif", "Importer des fichiers", "Saisie manuelle"),
        label_visibility="collapsed",
        on_change=reset_report,
    )
    frame: pd.DataFrame | None = None
    if entry_mode == "Exemple IndPenSim fictif":
        st.info("Jeu synthétique de démonstration, inspiré de mesures de fermentation ; ce ne sont pas les données officielles IndPenSim.")
        frame = make_demo()
    elif entry_mode == "Importer des fichiers":
        uploaded = st.file_uploader(
            "Déposez un ou plusieurs fichiers CSV ou Excel (.xlsx)",
            type=["csv", "xlsx"],
            accept_multiple_files=True,
            on_change=reset_report,
            help="Tout est lu dans le processus local Streamlit, sans envoi a une API d'IA.",
        )
        if uploaded:
            try:
                frame = combine_files([(f.name, f.getvalue()) for f in uploaded])
                st.success(f"{len(uploaded)} fichier(s) chargé(s)")
            except Exception as exc:
                st.error(f"Import impossible : {exc}")
    else:
        st.caption("Ajoutez ou modifiez les lignes directement dans le tableau.")
        initial = pd.DataFrame({
            "temps_h": [0, 4, 8, 12, 16, 20],
            "temperature_C": [37.0, 36.8, 37.1, 37.0, 37.2, 37.1],
            "biomasse_g_l": [0.2, 0.4, 0.9, 1.8, 2.9, 3.7],
        })
        frame = st.data_editor(initial, num_rows="dynamic", hide_index=True, key="manual_input", on_change=reset_report)
    if frame is not None and not frame.empty:
        st.caption(f"{len(frame):,} lignes · {len(frame.columns)} colonnes")
        st.dataframe(frame.head(5), hide_index=True, use_container_width=True)
        analyze = st.button("Lancer l'analyse", type="primary", use_container_width=True)
    else:
        analyze = False
        st.info("Chargez vos données pour commencer.")

with right:
    st.subheader("2 · Résultats")
    if frame is None or frame.empty:
        st.info("Les graphiques et statistiques apparaîtront ici après l'import.")
    else:
        numeric = detect_numeric_columns(frame)
        if not numeric:
            st.warning("Aucune variable numérique détectée. Vérifiez les formats, séparateurs et décimales.")
        else:
            x_options = list(frame.columns)
            preferred = next((c for c in x_options if c.lower() in {"temps_h", "time", "timestamp", "date"}), x_options[0])
            x_axis = st.selectbox("Axe horizontal", x_options, index=x_options.index(preferred))
            options = [c for c in numeric if c != x_axis]
            selected = st.multiselect("Variables affichées", options, default=options[:3])
            normalize = st.toggle("Comparer les tendances (valeurs normalisées)", value=False,
                                  help="Activez cette option pour comparer des grandeurs aux unités différentes.")
            tab_graph, tab_table, tab_result = st.tabs(["Graphique", "Tableau", "Analyse"])
            with tab_graph:
                if selected:
                    st.plotly_chart(line_chart(frame, x_axis, selected, normalize), use_container_width=True)
                else:
                    st.info("Sélectionnez au moins une variable.")
            with tab_table:
                st.dataframe(frame, hide_index=True, use_container_width=True)
                csv = frame.to_csv(index=False).encode("utf-8")
                st.download_button("Exporter les données (CSV)", csv, file_name="labia-donnees.csv", mime="text/csv")
            with tab_result:
                if analyze:
                    st.session_state["report"] = describe_data(frame)
                result = st.session_state.get("report")
                if result is None:
                    st.info("Cliquez sur « Lancer l'analyse » pour calculer le diagnostic.")
                else:
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Lignes", result["rows"])
                    m2.metric("Valeurs manquantes", result["missing"])
                    m3.metric("Variables numériques", len(result["numeric_columns"]))
                    st.markdown("**Alertes statistiques exploratoires**")
                    if result["alerts"]:
                        st.dataframe(pd.DataFrame(result["alerts"]), hide_index=True, use_container_width=True)
                    else:
                        st.success("Aucun point atypique signalé par la règle IQR.")
                    st.caption(
                        "Cette première version utilise des statistiques descriptives et la règle IQR, pas les quatre modèles IA. "
                        "Une alerte statistique ne constitue pas une erreur scientifique confirmée."
                    )

st.divider()
with st.expander("À venir : quatre modèles Hugging Face"):
    for model in MODELS:
        st.markdown(f"**[{model.name}]({model.hugging_face})** · {model.role} · {model.licence} · {model.status}")
    st.caption("Les modèles seront intégrés au cours des prochaines émissions, avec des tests CPU et des critères d'évaluation.")

st.caption("LabIA · Prototype pédagogique open source · Ne pas utiliser seul pour valider des conclusions scientifiques.")
