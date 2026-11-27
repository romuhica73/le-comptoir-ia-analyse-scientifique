import pytest

from labia.integrations import time_rcd


def test_identification():
    assert time_rcd.MODEL_REPO == "thu-sail-lab/Time-RCD"
    assert time_rcd.MODEL_LICENSE == "Apache-2.0"
    assert len(time_rcd.SOURCE_COMMIT) == 40


def test_invalid_variant_cannot_trigger_import_or_download():
    with pytest.raises(ValueError, match="variante"):
        time_rcd.load_detector("autre")
