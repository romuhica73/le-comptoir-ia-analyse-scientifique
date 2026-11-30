"""Composants de présentation LabIA : clairs, sobres et sans données inventées."""
from __future__ import annotations

import streamlit as st


CSS = """
<style>
:root {--lab-navy:#122A43; --lab-blue:#2469D9; --lab-muted:#617890;}
[data-testid="stAppViewContainer"] {background:#F7F9FD;}
.block-container {padding:2.6rem 2rem 3rem; max-width:1510px;}
header[data-testid="stHeader"] {background:rgba(247,249,253,.92);}
button[data-testid="stBaseButton-header"] {display:none !important;}
[data-testid="stSidebar"] {
    background:#10263E; border-right:0;
    width:238px !important; min-width:238px !important;
}
[data-testid="stSidebarContent"] {padding-top:2.1rem;}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {color:#ECF4FF !important;}
[data-testid="stSidebar"] a {color:#9CC5FF !important;}
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background:#172F4A; border:1px solid #334B66; border-radius:12px;
}
[data-testid="stSidebar"] hr {border-color:#32465C;}
h1,h2,h3 {color:#102A47; letter-spacing:-.02em;}
[data-testid="stVerticalBlockBorderWrapper"] > div[style*="border"] {
    border:1px solid #E0E7F1; border-radius:17px;
    background:#FFFFFF; box-shadow:0 6px 24px rgba(20,50,82,.035);
}
[data-testid="stMetric"] {
    background:#F8FAFE; border:1px solid #E6EDF5; padding:.78rem;
    border-radius:12px;
}
[data-testid="stMetricValue"] {color:#183D62; font-weight:720;}
[data-testid="stMetricLabel"] {color:#5D7188;}
[data-testid="stFileUploader"] {border-radius:11px;}
[data-testid="stFileUploader"] section {
    background:#F5F9FF !important; border:1px dashed #ADC6E6 !important;
    border-radius:12px !important;
}
[data-testid="stFileUploader"] section:hover {border-color:#3176E3 !important;}
.stButton button[kind="primary"] {
    background:#2469D9 !important; color:white !important;
    border:1px solid #2469D9 !important;
    font-weight:680; border-radius:10px; min-height:2.9rem;
    box-shadow:0 5px 13px rgba(36,105,217,.15);
}
.stButton button:disabled {
    background:#E7EDF5 !important; color:#8494A8 !important;
    border-color:#E7EDF5 !important; box-shadow:none !important;
}
[data-testid="stTabs"] button {font-weight:550;}
[data-testid="stTabs"] button[aria-selected="true"] {font-weight:730;}
.lab-hero {display:flex;justify-content:space-between;align-items:flex-start;
    gap:2rem;margin:.5rem 0 1.32rem;}
.lab-label {font-size:.72rem; color:#507494; letter-spacing:.11em;
    font-weight:750; text-transform:uppercase; margin-bottom:.32rem;}
.lab-title {font-size:2.06rem; font-weight:790; letter-spacing:-.045em;
    line-height:1.17;color:#102C49;margin:0 0 .45rem;}
.lab-sub {color:#5E7790;font-size:.95rem;line-height:1.5;max-width:650px;}
.lab-flag {border:1px solid #DDE8F4;border-radius:999px;
    background:#FFFFFF; padding:.5rem .76rem; flex-shrink:0;
    font-size:.77rem; color:#365675; font-weight:650;}
.lab-flag span {color:#2D70D9;margin-right:.35rem;}
.lab-steps {display:grid;grid-template-columns:repeat(3,1fr);
    gap:10px;margin-bottom:1.4rem;}
.lab-step {display:flex;align-items:center;gap:12px;
    background:white;border:1px solid #E1E9F3;border-radius:12px;
    padding:.75rem .8rem;min-width:0;}
.lab-step-number {width:30px;height:30px;flex-shrink:0;border-radius:9px;
    display:flex;align-items:center;justify-content:center;
    font-size:.84rem;font-weight:800;background:#EDF3FA;color:#6682A0;}
.lab-step-title {font-size:.87rem;font-weight:680;color:#31506D;}
.lab-step--active {border-color:#9FC1ED;background:#F1F7FF;}
.lab-step--active .lab-step-number {background:#2469D9;color:white;}
.lab-step--done .lab-step-number {background:#DDF5EA;color:#148562;}
.lab-empty {min-height:274px;border:1px dashed #D6E3F2;
    border-radius:14px;background:
    linear-gradient(rgba(230,239,250,.32) 1px, transparent 1px),
    linear-gradient(90deg,rgba(230,239,250,.32) 1px, transparent 1px),
    #FBFCFF;background-size:28px 28px;
    display:flex;flex-direction:column;align-items:center;justify-content:center;
    text-align:center;padding:1.5rem;color:#67819B;}
.lab-empty-icon {width:49px;height:49px;display:flex;align-items:center;
    justify-content:center;border-radius:15px;background:#EAF3FF;
    color:#2A6BCE;font-size:1.6rem;margin-bottom:.75rem;}
.lab-empty-title {color:#264864;font-size:1.05rem;font-weight:750;margin:.15rem 0;}
.lab-empty-sub {max-width:315px;font-size:.87rem;line-height:1.55;}
.lab-kicker {font-size:.7rem; font-weight:750;letter-spacing:.08em;
    text-transform:uppercase;color:#67839E;margin:0 0 .3rem;}
.lab-note {font-size:.8rem;color:#69839D;line-height:1.55;}
.lab-sidebar-brand {font-size:1.7rem;color:white;font-weight:800;letter-spacing:-.06em;}
.lab-sidebar-kicker {font-size:.71rem;font-weight:670;color:#BDD5EF;letter-spacing:.04em;}
.lab-sidebar-row {display:flex;align-items:center;gap:.6rem;
    color:#E7F0FD;font-size:.87rem;padding:.53rem .65rem;
    border-radius:8px;margin:.2rem 0;}
.lab-sidebar-row--active {background:#20486D;}
.lab-sidebar-index {color:#8CB4E7;font-size:.73rem;font-weight:770;}
@media (max-width:1080px) {
    .block-container {padding:1.25rem 1rem 2rem;}
    .lab-title {font-size:1.72rem;}
    .lab-step-title {font-size:.79rem;}
}
@media (max-width:820px) {
    .lab-hero {display:block;}
    .lab-flag {display:inline-flex;margin-top:.7rem;}
    .lab-steps {grid-template-columns:1fr;gap:6px;}
    .lab-empty {min-height:230px;}
}
</style>
"""


def inject_style() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def render_hero(*, has_data: bool, analyzed: bool) -> None:
    status = "Analyse disponible" if analyzed else ("Données chargées" if has_data else "En attente de données")
    st.markdown(
        '<div class="lab-hero"><div>'
        '<div class="lab-label">LE COMPTOIR DE L’IA  /  LABORATOIRE SCIENTIFIQUE</div>'
        '<div class="lab-title">Analyse de données expérimentales</div>'
        '<div class="lab-sub">Importez des mesures CSV ou Excel, vérifiez leur qualité '
        'et consultez vos résultats en courbes ou en tableaux.</div>'
        '</div><div class="lab-flag"><span>●</span>' + status + '</div></div>',
        unsafe_allow_html=True,
    )


def render_steps(*, has_data: bool, analyzed: bool) -> None:
    stage = 3 if analyzed else (2 if has_data else 1)
    names = ("Importer les données", "Préparer l’analyse", "Lire les résultats")
    pieces = ['<div class="lab-steps">']
    for number, name in enumerate(names, start=1):
        variant = "lab-step--active" if number == stage else ("lab-step--done" if number < stage else "")
        pieces.append(
            f'<div class="lab-step {variant}"><div class="lab-step-number">'
            f'{number:02d}</div><div class="lab-step-title">{name}</div></div>'
        )
    pieces.append("</div>")
    st.markdown("".join(pieces), unsafe_allow_html=True)


def empty_panel(title: str, subtitle: str, *, icon: str = "↗") -> None:
    # Texte constant défini dans le code : aucun HTML provenant des imports utilisateur.
    st.markdown(
        '<div class="lab-empty"><div class="lab-empty-icon">' + icon + '</div>'
        '<div class="lab-empty-title">' + title + '</div>'
        '<div class="lab-empty-sub">' + subtitle + '</div></div>',
        unsafe_allow_html=True,
    )
