"""LabIA — poste d'analyse scientifique local.

Une seule page : (1) importer ou saisir, (2) analyser, (3) consulter.
Version émission : diagnostic descriptif IQR, sans inférence Hugging Face.
"""
from __future__ import annotations

import hashlib

import pandas as pd
import streamlit as st

from labia.analysis import describe_data
from labia.data_io import SOURCE_COLUMN, combine_files, detect_numeric_columns
from labia.demo import make_demo
from labia.plots import line_chart

st.set_page_config(
    page_title="LabIA — Analyse scientifique",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Design sobre, technique et lisible. Aucune navigation artificielle.
st.markdown("""
<style>
:root { --ink:#142B46; --accent:#2869DC; --line:#E4ECF4; }
.block-container { padding:2.05rem 2.4rem 3.2rem; max-width:1540px; }
[data-testid="stAppViewContainer"] { background:#F8FAFE; }
[data-testid="stSidebar"] { background:#102946; border-right:0; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] small,
[data-testid="stSidebar"] span { color:#EAF3FF !important; }
[data-testid="stSidebar"] a {color:#CEE1FF !important;}
h1, h2, h3, [data-testid="stHeading"] { color:#142B46; letter-spacing:-0.025em; }
[data-testid="stVerticalBlockBorderWrapper"] > div[style*="border"] {
  border:1px solid #E1E9F3; border-radius:17px;
  background:#FFFFFF; box-shadow:0 6px 20px rgba(13,40,78,.028);
}
div[data-testid="stMetric"] {
  background:white; border:1px solid #E3ECF5; border-radius:12px;
  padding:.65rem .85rem;
}
div[data-testid="stMetric"] label { color:#60748D; }
div[data-testid="stMetricValue"] { color:#173451; }
div.stButton > button[kind="primary"] {
  background:#2467D8; border-color:#2467D8; border-radius:11px;
  font-weight:650; min-height:2.95rem;
}
.labeyebrow {color:#62809B; font-size:.75rem; font-weight:700;
  letter-spacing:.12em; text-transform:uppercase; margin-bottom:.3rem;}
.labhead {color:#112A48; font-size:2.15rem; line-height:1.13;
  font-weight:780; letter-spacing:-.042em; margin:.05rem 0 .45rem;}
.labsub { color:#687E94; font-size:.96rem; line-height:1.5; margin-bottom:1.2rem;}
.labsteps {display:grid; grid-template-columns:repeat(3,1fr); gap:9px; margin:.65rem 0 1.55rem;}
.labstep {border:1px solid #DFE8F3; background:#fff; border-radius:12px;
 padding:.67rem .9rem; display:flex; align-items:center; gap:11px;
 font-size:.84rem; color:#33506B; font-weight:650;}
.labstep b {display:flex; width:30px; height:30px; border-radius:9px;
 align-items:center; justify-content:center; background:#EAF1FC; color:#235FD1;}
.labstep.current {border-color:#9BBDEC; background:#F3F8FF;}
.labtag {display:inline-flex; background:#E9F1FF; color:#2466C7;
 border:1px solid #D9E8FF; border-radius:999px; padding:.25rem .7rem;
 font-size:.73rem; font-weight:700;}
.labfoot {font-size:.77rem; color:#7E91A3; margin-top:1rem;}
@media (max-width:950px) {
  .block-container {padding:1.2rem .85rem 2rem;}
  .labsteps {grid-template-columns:1fr; gap:6px;}
  .labhead {font-size:1.75rem;}
}
</style>
""", unsafe_allow_html=True)


def signature_for_frame(frame: pd.DataFrame) -> str:
    """L'analyse est invalidée dès qu'une valeur ou source est modifiée."""
    h = hashlib.sha256()
    h.update(str(tuple(frame.columns)).encode())
    h.update(pd.util.hash_pandas_object(frame, index=True).values.tobytes())
    return h.hexdigest()


with st.sidebar:
    st.markdown("## LabIA")
    st.caption("Le Comptoir de l'IA · Fil rouge scientifique")
    st.divider()
    st.markdown("**ESPACE D'ANALYSE**")
    st.markdown("01 — Importer les données")
    st.markdown("02 — Lancer l'analyse")
    st.markdown("03 — Lire les résultats")
    st.divider()
    st.markdown("**À PROPOS**")
    st.caption("Traitement sur ce poste, sans appel à un service d'inférence distant.")
    st.caption("Modèles Hugging Face : intégration prévue au fil des émissions.")
    st.caption("Démonstration scientifique · v0.2 (préparation émission)")
    st.markdown("[Code et documentation GitHub](https://github.com/romuhica73/le-comptoir-ia-analyse-scientifique)")

st.markdown('<div class="labeyebrow">Laboratoire de données · Le Comptoir de l’IA</div>', unsafe_allow_html=True)
st.markdown('<div class="labhead">Analyse scientifique</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="labsub">Importez vos mesures. LabIA vous aide à les visualiser, '
    'à vérifier leur qualité et à repérer des points à examiner.</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="labsteps">'
    '<div class="labstep current"><b>01</b> Importer les données</div>'
    '<div class="labstep"><b>02</b> Lancer l’analyse</div>'
    '<div class="labstep"><b>03</b> Consulter les résultats</div>'
    '</div>',
    unsafe_allow_html=True,
)

source_col, result_col = st.columns([0.89, 1.65], gap="large")

with source_col:
    with st.container(border=True):
        st.subheader("01  Données à analyser")
        entry_mode = st.radio(
            "Mode de saisie",
            ("Exemple", "Importer CSV / Excel", "Saisie manuelle"),
            horizontal=False,
            label_visibility="collapsed",
            key="labia_input_mode",
        )
        frame: pd.DataFrame | None = None
        if entry_mode == "Exemple":
            st.caption("Deux lots de fermentation entièrement synthétiques, créés pour l'émission.")
            frames = [
                make_demo("LOT-TEST-01", with_anomaly=False),
                make_demo("LOT-TEST-02", with_anomaly=True),
            ]
            frame = pd.concat(frames, ignore_index=True)
            st.info("Jeu fictif. Il ne provient pas des mesures officielles IndPenSim.", icon="ℹ️")
        elif entry_mode == "Importer CSV / Excel":
            uploads = st.file_uploader(
                "Déposez un ou plusieurs CSV / Excel (.xlsx)",
                type=["csv", "xlsx"], accept_multiple_files=True,
                help="Première feuille Excel uniquement. 20 fichiers maximum.",
                key="labia_uploaded_files",
            )
            if uploads:
                try:
                    frame = combine_files([(f.name, f.getvalue()) for f in uploads])
                    st.success(f"{len(uploads)} fichier(s) chargé(s).")
                except ValueError as exc:
                    st.error(str(exc))
        else:
            st.caption("Modifiez, ajoutez ou retirez des lignes avant de lancer l'analyse.")
            initial = pd.DataFrame({
                "temps_h": [0, 4, 8, 12, 16, 20],
                "temperature_C": [37.0, 36.8, 37.1, 37.0, 37.2, 37.1],
                "biomasse_g_l": [0.2, 0.4, 0.9, 1.8, 2.9, 3.7],
            })
            frame = st.data_editor(
                initial, num_rows="dynamic", hide_index=True,
                key="labia_manual_data", width="stretch",
            )

        filtered: pd.DataFrame | None = None
        if frame is not None and not frame.empty:
            # Un import multiple n'implique pas que les lots sont combinables.
            group_col = None
            if SOURCE_COLUMN in frame.columns and frame[SOURCE_COLUMN].nunique(dropna=True) > 1:
                group_col = SOURCE_COLUMN
            elif "lot" in frame.columns and frame["lot"].nunique(dropna=True) > 1:
                group_col = "lot"
            elif "batch" in frame.columns and frame["batch"].nunique(dropna=True) > 1:
                group_col = "batch"
            if group_col is not None:
                groups = frame[group_col].dropna().astype(str).unique().tolist()
                chosen = st.selectbox("Fichier ou lot à examiner", groups, key="labia_group_choice")
                filtered = frame.loc[frame[group_col].astype(str) == chosen].copy()
                st.caption("Chaque lot est analysé séparément, sans fusion artificielle de ses mesures.")
            else:
                filtered = frame.copy()
            st.caption(f"{len(filtered):,} mesures · {len(filtered.columns)} colonnes")
            with st.expander("Aperçu des cinq premières lignes", expanded=False):
                st.dataframe(filtered.head(5), hide_index=True, width="stretch")
        else:
            st.info("Choisissez l'exemple ou importez un fichier pour commencer.")

    with st.container(border=True):
        st.subheader("02  Paramètres d'analyse")
        selected_columns: list[str] = []
        x_axis = ""
        normalize = False
        analysis_triggered = False
        if filtered is not None and not filtered.empty:
            numeric = detect_numeric_columns(filtered)
            if numeric:
                all_columns = [str(x) for x in filtered.columns]
                preferred = next(
                    (name for name in all_columns
                     if name.lower() in {"temps_h", "time", "timestamp", "date", "temps", "heure"}),
                    all_columns[0],
                )
                x_axis = st.selectbox("Axe horizontal", all_columns, index=all_columns.index(preferred))
                y_choices = [name for name in numeric if name != x_axis]
                focus = next(
                    (name for name in y_choices if "oxygene" in name.lower() or "oxygen" in name.lower()),
                    y_choices[0] if y_choices else None,
                )
                selected_columns = st.multiselect(
                    "Mesures à afficher", y_choices,
                    default=[focus] if focus is not None else [], key="labia_variables",
                    help="Les mesures utilisent leurs unités d'origine sauf si la normalisation est activée.",
                )
                normalize = st.toggle(
                    "Normaliser les courbes", value=False,
                    help="Pour comparer les tendances de variables ayant des unités différentes.",
                )
                analysis_triggered = st.button(
                    "Lancer l'analyse", type="primary", use_container_width=True,
                    disabled=not bool(numeric),
                )
                st.caption("Première étape : statistiques descriptives et points atypiques (IQR). L'IA arrivera ensuite.")
            else:
                st.warning("Aucune mesure numérique détectée. Vérifiez le format des nombres.")
        else:
            st.button("Lancer l'analyse", type="primary", use_container_width=True, disabled=True)

with result_col:
    st.subheader("03  Résultats de l'expérience")
    if filtered is None or filtered.empty:
        st.info("Vos graphiques et résultats apparaîtront ici après le chargement des données.")
    else:
        token = signature_for_frame(filtered)
        if analysis_triggered:
            st.session_state["labia_report"] = {
                "token": token,
                "result": describe_data(filtered),
            }
        cached = st.session_state.get("labia_report")
        valid_report = cached is not None and cached["token"] == token
        report = cached["result"] if valid_report else None
        total_flagged = sum(row["Points signalés"] for row in report["alerts"]) if report else 0
        m1, m2, m3, m4 = st.columns(4, gap="small")
        m1.metric("Mesures", f"{len(filtered):,}")
        m2.metric("Variables", len(detect_numeric_columns(filtered)))
        m3.metric("Valeurs absentes", int(filtered.isna().sum().sum()))
        m4.metric("Points atypiques", str(total_flagged) if report else "—")

        with st.container(border=True):
            graphic_tab, table_tab, summary_tab = st.tabs(["Graphique", "Tableau", "Synthèse"])
            with graphic_tab:
                if x_axis and selected_columns:
                    st.plotly_chart(
                        line_chart(filtered, x_axis, selected_columns,
                                   normalize=normalize, show_outliers=valid_report),
                        width="stretch", config={"displaylogo": False},
                    )
                    if valid_report:
                        st.caption("Cercles rouges : observations signalées par la règle statistique IQR.")
                    else:
                        st.caption("Aperçu des mesures. Cliquez sur « Lancer l’analyse » pour identifier les points atypiques.")
                else:
                    st.info("Choisissez une mesure et un axe horizontal pour afficher une courbe.")
            with table_tab:
                st.dataframe(filtered, width="stretch", hide_index=True, height=355)
                st.download_button(
                    "Télécharger le tableau CSV",
                    filtered.to_csv(index=False).encode("utf-8-sig"),
                    file_name="labia-mesures.csv", mime="text/csv", use_container_width=True,
                )
            with summary_tab:
                if report is None:
                    st.info("Lancez l'analyse pour obtenir les statistiques exploratoires.")
                else:
                    st.markdown("#### Bilan descriptif")
                    st.markdown(
                        f"{report['rows']} lignes, {report['columns']} colonnes, "
                        f"{report['missing']} valeurs absentes et "
                        f"{report['duplicates']} lignes identiques."
                    )
                    if report["alerts"]:
                        st.warning(
                            f"{total_flagged} observation(s) atypique(s) signalée(s) : "
                            "vérification expérimentale recommandée."
                        )
                        st.dataframe(pd.DataFrame(report["alerts"]), hide_index=True, width="stretch")
                        st.download_button(
                            "Exporter les alertes CSV",
                            pd.DataFrame(report["alerts"]).to_csv(index=False).encode("utf-8-sig"),
                            file_name="labia-alertes.csv", mime="text/csv",
                        )
                    else:
                        st.success("Aucun point atypique identifié par la règle IQR sur ce lot.")
                    st.caption(
                        "Méthode : seuil interquartile 1,5 × IQR. Une valeur atypique "
                        "n'est pas nécessairement une erreur, une anomalie biologique "
                        "ou une preuve de défaut du procédé."
                    )
        if valid_report:
            st.success("Analyse statistique terminée. Les modèles Hugging Face ne sont pas encore raccordés.")
        else:
            st.caption("Prêt pour l'analyse statistique locale. Aucun modèle d'IA exécuté.")

st.markdown(
    '<div class="labfoot">LabIA · Application locale de démonstration · '
    'Aucune conclusion expérimentale ne doit reposer uniquement sur ce prototype.</div>',
    unsafe_allow_html=True,
)
