"""Contrôles du parcours de départ de l'interface, sans données inventées."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def test_initial_interface_is_blank_and_action_disabled():
    at = AppTest.from_file(APP, default_timeout=20).run()
    assert not at.exception
    assert any("Analyse de données expérimentales" in str(m.value) for m in at.markdown)
    assert not at.metric
    assert not at.get("plotly_chart")
    assert "labia_report" not in at.session_state
    assert at.button[0].disabled
    assert len(at.tabs) == 3


def test_manual_mode_is_initially_blank():
    at = AppTest.from_file(APP, default_timeout=20).run()
    at.radio[0].set_value("Saisir des mesures").run()
    assert not at.exception
    assert not at.metric
    assert not at.get("plotly_chart")
    assert at.button[0].disabled


def test_empty_summary_and_chart_do_not_display_results():
    at = AppTest.from_file(APP, default_timeout=20).run()
    markdown = "\n".join(str(m.value) for m in at.markdown)
    assert "Aucune analyse pour le moment" in markdown
    assert "En attente d’analyse" in markdown
