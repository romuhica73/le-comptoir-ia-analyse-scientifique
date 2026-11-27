"""Tests de l'écran à vide : aucune donnée ni mesure fictive au démarrage."""
from pathlib import Path

from streamlit.testing.v1 import AppTest


APP = str(Path(__file__).resolve().parents[1] / "app.py")


def test_initial_interface_has_no_data_or_graph():
    at = AppTest.from_file(APP, default_timeout=20).run()
    assert not at.exception
    assert any("Analyse de données expérimentales" in str(m.value) for m in at.markdown)
    assert len(at.metric) == 0
    assert len(at.get("plotly_chart")) == 0
    assert "labia_report" not in at.session_state
    assert at.button[0].disabled
    assert len(at.tabs) == 3


def test_manual_mode_is_initially_blank():
    at = AppTest.from_file(APP, default_timeout=20).run()
    at.radio[0].set_value("Saisie manuelle").run()
    assert not at.exception
    assert len(at.metric) == 0
    assert len(at.get("plotly_chart")) == 0
    assert at.button[0].disabled
