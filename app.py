"""LabIA : espace d'analyse scientifique minimal, local et pédagogique.

L'utilisateur importe ou saisit ses propres mesures. Aucun exemple n'est chargé
automatiquement. Les diagnostics actuels sont statistiques, jamais présentés comme IA.
"""
from __future__ import annotations

import hashlib

import pandas as pd
import streamlit as st

from labia.analysis import describe_data
from labia.data_io import SOURCE_COLUMN, combine_files, detect_numeric_columns
from labia.plots import line_chart
from labia.ui import empty_panel, inject_style, render_hero, render_steps

st.set_page_config(
    page_title="LabIA — Analyse scientifique",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_style()


def fingerprint(frame: pd.DataFrame, mode: str, origin: str) -> str:
    """Empêche la réutilisation d'anciens résultats après modification de données."""
    sha = hashlib.sha256()
    sha.update(mode.encode("utf-8"))
    sha.update(origin.encode("utf-8"))
    sha.update(str(tuple(frame.columns)).encode("utf-8"))
    sha.update(pd.util.hash_pandas_object(frame, index=True).values.tobytes())
    return sha.hexdigest()


def export_csv(frame: pd.DataFrame) -> bytes:
    """CSV lisible dans Excel français : point-virgule et décimales à virgule."""
    return frame.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig")


with st.sidebar:
    st.markdown(
        '<div class="lab-sidebar-brand">◈ LabIA</div>'
        '<div class="lab-sidebar-kicker">LE COMPTOIR DE L’IA</div>',
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown(
        '<div class="lab-sidebar-row lab-sidebar-row--active">'
        '<span class="lab-sidebar-index">01</span> Analyse scientifique</div>',
        unsafe_allow_html=True,
    )
    st.caption("Vos données et vos analyses, dans un espace unique.")
    st.divider()
    st.markdown("**LE PROJET**")
    st.caption("Traitement local. Aucun fichier envoyé à une API d’IA.")
    st.markdown("[Dépôt GitHub](https://github.com/romuhica73/le-comptoir-ia-analyse-scientifique)")
    st.markdown("[Méthode d'import IndPenSim](https://github.com/romuhica73/le-comptoir-ia-analyse-scientifique/blob/feature/emission-02-interface-vierge-time-rcd/docs/DATASET_HF_PREPARATION.md)")
    with st.expander("Les moteurs IA prévus"):
        st.caption("Time-RCD · anomalie")
        st.caption("Granite TinyTimeMixer · prévision")
        st.caption("MOMENT · reconstruction")
        st.caption("TabICLv2 · prédiction tabulaire")
        st.caption("Leurs résultats ne sont pas encore disponibles dans LabIA.")
    st.divider()
    st.caption("LabIA · prototype de recherche · version 0.3")

# Emplacements rendus après calcul de l'état, mais affichés avant l'espace de travail.
hero_slot = st.empty()
steps_slot = st.empty()

source_col, result_col = st.columns([0.96, 1.53], gap="large")

with source_col:
    with st.container(border=True):
        st.markdown("#### 01  ·  Données expérimentales")
        mode = st.radio(
            "Choisir la source",
            ("Importer des fichiers", "Saisir des mesures"),
            horizontal=True, label_visibility="collapsed",
            key="labia_source_mode",
        )
        frame: pd.DataFrame | None = None
        origin = "sans-source"
        if mode == "Importer des fichiers":
            uploads = st.file_uploader(
                "Déposez un ou plusieurs fichiers CSV ou Excel",
                accept_multiple_files=True,
                type=["csv", "xlsx"],
                key="labia_uploads",
                help="Les fichiers restent dans l'application Streamlit exécutée sur votre Mac.",
            )
            st.caption("CSV / Excel (.xlsx) · import multiple · limite de 50 Mo par fichier")
            if uploads:
                try:
                    frame = combine_files([(item.name, item.getvalue()) for item in uploads])
                    st.success(f"{len(uploads)} fichier(s) chargé(s).")
                except ValueError as exc:
                    st.error(f"Import impossible : {exc}")
        else:
            st.caption("Ajoutez vos propres lignes. Aucune valeur n'est préremplie.")
            blank = pd.DataFrame({
                "temps_h": pd.Series(dtype="float64"),
                "mesure_1": pd.Series(dtype="float64"),
            })
            frame = st.data_editor(
                blank, hide_index=True, num_rows="dynamic",
                key="labia_manual_empty_editor", width="stretch",
            )
            origin = "saisie-directe"

        selected_frame: pd.DataFrame | None = None
        if frame is not None and not frame.empty:
            group_col = None
            if SOURCE_COLUMN in frame.columns and frame[SOURCE_COLUMN].nunique(dropna=True) > 1:
                group_col = SOURCE_COLUMN
            elif "lot" in frame.columns and frame["lot"].nunique(dropna=True) > 1:
                group_col = "lot"
            elif "batch" in frame.columns and frame["batch"].nunique(dropna=True) > 1:
                group_col = "batch"
            if group_col is not None:
                options = frame[group_col].dropna().astype(str).unique().tolist()
                current = st.selectbox("Jeu de mesures à examiner", options, key="labia_group_choice")
                selected_frame = frame.loc[frame[group_col].astype(str) == current].copy()
                origin = f"{group_col}:{current}"
                if SOURCE_COLUMN in frame:
                    st.caption("Chaque fichier est sélectionné séparément : aucune fusion implicite des courbes.")
            else:
                selected_frame = frame.copy()
                origin = (
                    frame[SOURCE_COLUMN].iloc[0]
                    if SOURCE_COLUMN in frame.columns else origin
                )
            st.caption(f"{len(selected_frame):,} lignes · {len(selected_frame.columns)} colonnes")
            with st.expander("Vérifier les premières lignes", expanded=False):
                st.dataframe(selected_frame.head(5), hide_index=True, width="stretch")
        else:
            st.caption("Aucune donnée sélectionnée pour le moment.")

    with st.container(border=True):
        st.markdown("#### 02  ·  Préparer l’analyse")
        plot_frame: pd.DataFrame | None = selected_frame
        x_axis = ""
        selected_vars: list[str] = []
        normalize = False
        clicked = False
        is_valid = selected_frame is not None and not selected_frame.empty
        columns = detect_numeric_columns(selected_frame) if is_valid else []
        if is_valid and columns:
            x_options = list(selected_frame.columns)
            preferred = next(
                (name for name in x_options if name.lower()
                 in {"temps_h", "time", "timestamp", "date", "temps", "heure"}),
                None,
            )
            # Sans axe explicite, l'indice des lignes reste un axe exploitable.
            selector_options = ["Ordre des observations"] + x_options
            x_choice = st.selectbox(
                "Axe horizontal", selector_options,
                index=selector_options.index(preferred) if preferred else 0,
            )
            if x_choice == "Ordre des observations":
                plot_frame = selected_frame.copy()
                x_axis = "__observation__"
                plot_frame[x_axis] = range(1, len(plot_frame) + 1)
            else:
                x_axis = x_choice
            y_options = [name for name in columns if name != x_axis]
            selected_vars = st.multiselect(
                "Mesures à afficher", y_options,
                default=y_options[:1],
                help="Une variable par défaut : des unités différentes ne doivent pas être mélangées par erreur.",
            )
            if len(selected_vars) > 1:
                normalize = st.toggle(
                    "Comparer les tendances (normalisation)",
                    value=False,
                    help="Les courbes sont alors converties en écarts-types pour comparer leurs variations.",
                )
                if not normalize:
                    st.caption("Attention : ces variables peuvent avoir des unités différentes.")
            clicked = st.button(
                "Lancer l’analyse", type="primary", use_container_width=True,
                disabled=not selected_vars,
            )
            st.caption("Diagnostic exploratoire : règle statistique IQR. Les modèles Hugging Face seront intégrés progressivement.")
        else:
            if is_valid:
                st.warning("Aucune colonne numérique détectée. Vérifiez le format des nombres.")
            else:
                st.markdown(
                    '<div class="lab-note">Ajoutez des mesures pour choisir les variables '
                    'et activer le contrôle.</div>',
                    unsafe_allow_html=True,
                )
            st.button("Lancer l’analyse", type="primary", use_container_width=True, disabled=True)
            st.caption("L'analyse ne démarre jamais automatiquement.")

with result_col:
    st.markdown("#### 03  ·  Explorer les résultats")
    has_data = selected_frame is not None and not selected_frame.empty
    token = fingerprint(selected_frame, mode, str(origin)) if has_data else ""
    if clicked and has_data and columns:
        with st.spinner("Calcul des indicateurs statistiques…"):
            st.session_state["labia_report"] = {
                "token": token,
                "result": describe_data(selected_frame),
            }

    cached = st.session_state.get("labia_report")
    report = cached["result"] if cached and cached["token"] == token and has_data else None
    with st.container(border=True):
        tab_graph, tab_table, tab_summary = st.tabs(["Graphique", "Tableau", "Synthèse"])
        with tab_graph:
            if report is None:
                empty_panel(
                    "Aucune analyse pour le moment",
                    "Importez des mesures, choisissez une variable puis lancez l’analyse.",
                    icon="↗",
                )
            elif selected_vars and plot_frame is not None:
                st.plotly_chart(
                    line_chart(
                        plot_frame, x_axis, selected_vars,
                        normalize=normalize, show_outliers=True,
                    ),
                    width="stretch", config={"displaylogo": False},
                )
                st.caption(
                    "Cercles rouges : points signalés par la règle IQR. "
                    "Il ne s'agit pas d'une prédiction d'IA."
                )
            else:
                empty_panel("Aucune variable sélectionnée", "Choisissez une mesure à afficher.")
        with tab_table:
            if not has_data:
                empty_panel("Tableau vide", "Les lignes importées apparaîtront ici.", icon="▦")
            else:
                st.dataframe(selected_frame, hide_index=True, height=355, width="stretch")
                st.download_button(
                    "Exporter les données (CSV)",
                    export_csv(selected_frame),
                    file_name="labia-donnees.csv",
                    mime="text/csv", use_container_width=True,
                )
        with tab_summary:
            if report is None:
                empty_panel("En attente d’analyse", "Lancez l’analyse pour obtenir le bilan statistique.", icon="◎")
            else:
                m1, m2, m3 = st.columns(3)
                m1.metric("Lignes", report["rows"])
                m2.metric("Données absentes", report["missing"])
                m3.metric("Doublons", report["duplicates"])
                st.markdown("**Points à examiner**")
                if report["alerts"]:
                    alert_frame = pd.DataFrame(report["alerts"])
                    st.warning("Des valeurs atypiques ont été signalées. Elles doivent être vérifiées.")
                    st.dataframe(alert_frame, hide_index=True, width="stretch")
                    st.download_button(
                        "Exporter les alertes (CSV)", export_csv(alert_frame),
                        file_name="labia-alertes.csv", mime="text/csv",
                    )
                else:
                    st.info("Aucune valeur atypique identifiée par la règle IQR.")
                st.caption(
                    "Cette méthode compare les observations à un seuil statistique (1,5 × IQR). "
                    "Elle ne diagnostique pas une erreur expérimentale ou biologique."
                )

# Les emplacements d'en-tête dépendent du vrai statut, pas de données de démonstration.
with hero_slot.container():
    render_hero(has_data=has_data, analyzed=report is not None)
with steps_slot.container():
    render_steps(has_data=has_data, analyzed=report is not None)

st.caption(
    "LabIA · Banc d’essai pédagogique local · Aucun résultat ne doit être "
    "utilisé seul pour conclure sur une expérience."
)
