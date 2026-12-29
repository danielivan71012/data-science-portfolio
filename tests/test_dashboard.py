"""Uses the Streamlit app the way a visitor would."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent / "projects" / "07-used-cars-streamlit-app"
pytestmark = pytest.mark.skipif(not (PROJECT / "data").exists(), reason="the course data is not in the repository")


@pytest.fixture
def app(monkeypatch):
    monkeypatch.chdir(PROJECT)
    return AppTest.from_file(str(PROJECT / "app.py"), default_timeout=60).run()


def test_opens_without_errors(app):
    assert not app.exception
    assert app.metric


def ads(app):
    return int(app.metric[0].value.replace(",", ""))


def test_filters_change_the_numbers(app):
    everything = ads(app)
    app.sidebar.multiselect[0].select("SUV").run()
    assert not app.exception
    assert 0 < ads(app) < everything


def test_says_when_nothing_matches(app):
    app.sidebar.slider[0].set_range(0, 0).run()  # the cheapest ad costs 1 USD
    assert not app.exception
    assert app.warning
    assert not app.metric
