"""Interface LabIA · Emission pédagogique · état initial volontairement vide.

L'import et le diagnostic statistique existent, mais aucun fichier ni modèle
n'est chargé automatiquement. L'intégration IA est progressive et documentée.
"""
from __future__ import annotations

import hashlib

import pandas as pd
import streamlit as st

from labia.analysis import describe_data
from labia.data_io import SOURCE_COLUMN, combine_files, detect_numeric_columns
from labia.plots import line_chart

st.set_page_config(
    page_title="LabIA — Analyse scientifique",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.block-container { padding:2rem 2.3rem 3rem; max-width:1420px; }
[data-testid="stAppViewContainer"] { background:#F8FAFD; }
[data-testid="stSidebar"] { background:#102744; border-right:0; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span { color:#E9F2FF !important; }
h1,h2,h3 { color:#142B46; letter-spacing:-.02em; }
div[data-testid="stVerticalBlockBorderWrapper"] > div[style*="border"] {
 background:white; border:1px solid #E1E9F3; border-radius:17px;
 box-shadow:0 6px 20px rgba(13,40,78,.028);
}
div[data-testid="stMetric"] {
 background:white; border:1px solid #E3ECF5; border-radius:12px; padding:.7rem;
}
div.stButton > button[kind="primary"] {
 background:#2368D6; border-color:#2368D6; border-radius:11px;
 font-weight:650; min-height:2.9rem;
}
.labeyebrow {color:#587B9D; font-size:.75rem; font-weight:720;
 letter-spacing:.12em; text-transform:uppercase; margin-bottom:.35rem;}
.labhead {color:#112A48; font-size:2.12rem; line-height:1.13;
 font-weight:770; letter-spacing:-.04em; margin:.05rem 0 .4rem;}
.labsub {color:#667F98; font-size:.97rem; line-height:1.5; margin-bottom:1.2rem;}
.labsteps {display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:.65rem 0 1.5rem;}
.labstep {border:1px solid #DDE7F4;background:white;border-radius:12px;
 padding:.8rem .85rem;display:flex;align-items:center;gap:11px;
 color:#36516F;font-size:.86rem;font-weight:650;}
.labstep b {display:flex;width:29px;height:29px;align-items:center;
 justify-content:center;border-radius:9px;background:#EAF1FD;color:#2764CA;}
.labstep:first-child {background:#F1F7FF;border-color:#A8C6EE;}
.labempty {padding:2.5rem 1rem;text-align:center;border:1px dashed #CAD9E9;
 border-radius:15px;background:#FAFCFF;color:#687F99;}
.labempty strong {display:block;color:#26435D;font-size:1.03rem;margin:.5rem 0;}
@media (max-width:950px) {
 .block-container {padding:1.1rem .7rem 2rem;}
 .labsteps {grid-template-columns:1fr;gap:6px;}
 .labhead {font-size:1.75rem;}
}
</style>
""", unsafe_allow_html=True)


def frame_fingerprint(frame: pd.DataFrame) -> str:
    """L'analyse n'est valide que pour les données actuellement sélectionnées."""
    sha = hashlib.sha256()
    sha.update(str(tuple(frame.columns)).encode())
    sha.update(pd.util.hash_pandas_object(frame, index=True).values.tobytes())
    return sha.hexdigest()


def empty_state(title: str, subtitle: str) -> None:
    st.markdown(
        '<div class="labempty"><div style="font-size:1.5rem">◇</div>'
        f'<strong>{title}</strong><div>{subtitle}</div></div>',
        unsafe_allow_html=True,
    )


with st.sidebar:
    st.title("LabIA")
    st.caption("Le Comptoir de l'IA · laboratoire local")
    st.divider()
    st.markdown("**NOTRE PARCOURS**")
    st.markdown("01 — Importer")
    st.markdown("02 — Analyser")
    st.markdown("03 — Comprendre")
    st.divider()
    st.caption("Emissions pédagogiques · développement ouvert")
    st.caption("Aucun jeu de données ni modèle n'est chargé au démarrage.")
    st.markdown(
        "[Code source GitHub](https://github.com/romuhica73/le-comptoir-ia-analyse-scientifique)"
    )

st.markdown('<div class="labeyebrow">LE COMPTOIR DE L’IA · LABORATOIRE SCIENTIFIQUE</div>',
            unsafe_allow_html=True)
st.markdown('<div class="labhead">Analyse de données expérimentales</div>',
            unsafe_allow_html=True)
st.markdown('<div class="labsub">Un espace de travail pour importer des mesures, '
            'les analyser et explorer les résultats — à mesure que nous intégrons les modèles IA.</div>',
            unsafe_allow_html=True)
st.markdown(
    '<div class="labsteps">'
    '<div class="labstep"><b>01</b> Importer les données</div>'
    '<div class="labstep"><b>02</b> Lancer l’analyse</div>'
    '<div class="labstep"><b>03</b> Consulter les résultats</div>'
    '</div>',
    unsafe_allow_html=True,
)

source_col, result_col = st.columns([.91, 1.65], gap="large")

with source_col:
    with st.container(border=True):
        st.subheader("01  Données à analyser")
        mode = st.radio(
            "Mode d'entrée", ("Importer CSV / Excel", "Saisie manuelle"),
            label_visibility="collapsed", key="mode_entree_labia",
        )
        frame: pd.DataFrame | None = None
        if mode == "Importer CSV / Excel":
            uploads = st.file_uploader(
                "Sélectionner un ou plusieurs fichiers",
                type=["csv", "xlsx"], accept_multiple_files=True,
                help="CSV et Excel (.xlsx). Les fichiers sont traités sur votre ordinateur.",
                key="labia_uploads",
            )
            if uploads:
                try:
                    frame = combine_files([(file.name, file.getvalue()) for file in uploads])
                    st.success(f"{len(uploads)} fichier(s) importé(s).")
                except ValueError as exc:
                    st.error(str(exc))
            else:
                st.caption("Formats acceptés : CSV, XLSX · plusieurs fichiers possibles.")
        else:
            st.caption("Saisissez vos propres mesures : aucune valeur n'est préremplie.")
            blank = pd.DataFrame({
                "temps_h": pd.Series(dtype="float64"),
                "mesure_1": pd.Series(dtype="float64"),
            })
            frame = st.data_editor(
                blank, num_rows="dynamic", hide_index=True,
                key="labia_manual_empty_editor", width="stretch",
            )

        filtered: pd.DataFrame | None = None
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
                current = st.selectbox("Fichier ou lot", options, key="labia_group_choice")
                filtered = frame.loc[frame[group_col].astype(str) == current].copy()
                st.caption("Chaque groupe est étudié séparément.")
            else:
                filtered = frame.copy()
            st.caption(f"{len(filtered)} ligne(s) · {len(filtered.columns)} colonne(s)")

    with st.container(border=True):
        st.subheader("02  Analyse")
        x_axis = ""
        selected: list[str] = []
        normalize = False
        clicked = False
        if filtered is None or filtered.empty:
            st.caption("L'analyse sera disponible dès qu'un fichier ou des mesures seront ajoutés.")
            st.button("Lancer l'analyse", type="primary", use_container_width=True, disabled=True)
        else:
            numerics = detect_numeric_columns(filtered)
            if not numerics:
                st.warning("Aucune mesure numérique. Vérifiez le format des colonnes.")
                st.button("Lancer l'analyse", type="primary", use_container_width=True, disabled=True)
            else:
                names = list(filtered.columns)
                guessed = next(
                    (v for v in names if v.lower() in {"temps_h", "time", "timestamp", "date", "temps", "heure"}),
                    names[0],
                )
                x_axis = st.selectbox("Axe horizontal", names, index=names.index(guessed))
                columns = [v for v in numerics if v != x_axis]
                selected = st.multiselect("Mesures à afficher", columns, default=columns[:1])
                normalize = st.toggle(
                    "Normaliser les valeurs", value=False,
                    help="Utile pour comparer les tendances de grandeurs aux unités différentes.",
                )
                clicked = st.button(
                    "Lancer l'analyse", type="primary", use_container_width=True,
                    disabled=not bool(columns),
                )
        st.caption("Version actuelle : contrôles statistiques exploratoires. "
                   "L'intégration de Time-RCD et des autres modèles viendra progressivement.")

with result_col:
    st.subheader("03  Résultats")
    if filtered is None or filtered.empty:
        tab_chart, tab_table, tab_summary = st.tabs(["Graphique", "Tableau", "Synthèse"])
        with tab_chart:
            empty_state("Aucune donnée chargée", "Importez un fichier ou saisissez des mesures.")
        with tab_table:
            empty_state("Tableau vide", "Les observations importées apparaîtront ici.")
        with tab_summary:
            empty_state("Aucune analyse", "Lancez une analyse après l'import.")
    else:
        token = frame_fingerprint(filtered)
        if clicked:
            st.session_state["labia_report"] = {
                "token": token,
                "result": describe_data(filtered),
            }
        cached = st.session_state.get("labia_report")
        report = cached["result"] if cached and cached["token"] == token else None
        chart, table, summary = st.tabs(["Graphique", "Tableau", "Synthèse"])
        with chart:
            if report is None:
                empty_state("Prêt pour l'analyse", "Cliquez sur « Lancer l'analyse ».")
            elif x_axis and selected:
                st.plotly_chart(
                    line_chart(filtered, x_axis, selected, normalize=normalize,
                               show_outliers=True),
                    width="stretch", config={"displaylogo": False},
                )
                st.caption("Cercles rouges : observations atypiques selon le seuil IQR ; ce n'est pas une prédiction d'IA.")
            else:
                st.info("Sélectionnez une mesure pour visualiser le graphique.")
        with table:
            st.dataframe(filtered, width="stretch", hide_index=True, height=350)
            st.download_button(
                "Exporter CSV",
                filtered.to_csv(index=False).encode("utf-8-sig"),
                file_name="labia-mesures.csv", mime="text/csv",
            )
        with summary:
            if report is None:
                empty_state("Aucun résultat", "Lancez l'analyse pour obtenir les statistiques.")
            else:
                m1,m2,m3 = st.columns(3)
                m1.metric("Lignes", report["rows"])
                m2.metric("Valeurs manquantes", report["missing"])
                m3.metric("Doublons", report["duplicates"])
                if report["alerts"]:
                    st.warning("Observations statistiquement atypiques à vérifier.")
                    st.dataframe(pd.DataFrame(report["alerts"]), hide_index=True, width="stretch")
                else:
                    st.info("Aucune observation atypique identifiée par la règle IQR.")
                st.caption("Le seuil interquartile est descriptif : il ne prouve pas une cause biologique ou technique.")

st.caption("LabIA · Prototype pédagogique local · Aucun modèle IA exécuté dans cette interface pour le moment.")
