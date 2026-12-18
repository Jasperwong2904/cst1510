"""Additional offline practice cases, separate from the lecturer's tests."""

from unittest.mock import patch

import pandas as pd
import requests

from app_model.magnitude import MagnitudeFilter
from fetch_data import get_data, make_table, tidy_data


def test_includes_exact_boundary():
    sample = pd.DataFrame({"mag": [4.9, 5.0, 5.1]})
    actual = MagnitudeFilter(5).select(sample)
    assert actual["mag"].tolist() == [5.0, 5.1]


def test_ignores_bad_or_missing_magnitude():
    sample = pd.DataFrame({"mag": [None, "unknown", 4.8, 5.3]})
    assert MagnitudeFilter(5).select(sample)["mag"].tolist() == [5.3]


def test_filters_are_independent():
    sample = pd.DataFrame({"mag": [4.0, 5.0, 6.0]})
    lower, higher = MagnitudeFilter(4), MagnitudeFilter(6)
    assert len(higher.select(sample)) == 1
    assert len(lower.select(sample)) == 3
    assert len(sample) == 3


def test_no_matches():
    sample = pd.DataFrame({"mag": [2.5, 3.0]})
    assert MagnitudeFilter(5).select(sample).empty


def test_timeout_returns_none():
    with patch("fetch_data.requests.get", side_effect=requests.Timeout):
        assert get_data("https://example.invalid", {}) is None


def test_depth_comes_from_third_coordinate():
    event = {"properties": {"time": 0, "mag": 5.0, "place": "Practice",
                            "magType": "mb", "sig": 100, "tsunami": 0},
             "geometry": {"coordinates": [45, 12, 8.25]}}
    table = make_table({"features": [event]}, "features")
    assert tidy_data(table).iloc[0]["depth_km"] == 8.25
