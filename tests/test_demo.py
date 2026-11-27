from labia.demo import make_demo


def test_demo_disturbed_differs_from_control():
    control = make_demo("LOT-TEST-01", with_anomaly=False)
    disturbed = make_demo("LOT-TEST-02", with_anomaly=True)
    assert len(control) == len(disturbed) == 61
    assert control["pH"].min() > 6.5
    assert disturbed["pH"].min() < 5.2


def test_demo_is_deterministic():
    assert make_demo().equals(make_demo())
