"""Smoke test de l'interface Streamlit, hors navigateur, pour l'enregistrement."""
from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_interface_default_demo_runs_without_exception():
    app = Path(__file__).resolve().parents[1] / "app.py"
    at = AppTest.from_file(str(app), default_timeout=20).run()
    assert not at.exception
    assert at.button
    assert any("Analyse scientifique" in str(item.value) for item in at.markdown)


def test_interface_statistical_analysis_click():
    app = Path(__file__).resolve().parents[1] / "app.py"
    at = AppTest.from_file(str(app), default_timeout=20).run()
    assert not at.exception
    at.button[0].click().run()
    assert not at.exception
    assert "labia_report" in at.session_state
    assert at.session_state["labia_report"]["result"]["rows"] == 61
