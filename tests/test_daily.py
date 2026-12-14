import pandas as pd

from dpfs.daily import target_day


def _now(s):
    return pd.Timestamp(s, tz="Europe/Berlin")


def test_evening_run_forecasts_tomorrow():
    assert target_day(_now("2026-11-18 20:30")) == pd.Timestamp("2026-11-19")


def test_run_delayed_past_midnight_forecasts_today():
    assert target_day(_now("2026-11-19 02:47")) == pd.Timestamp("2026-11-19")


def test_run_delayed_into_late_morning_forecasts_today():
    assert target_day(_now("2026-11-19 11:30")) == pd.Timestamp("2026-11-19")
