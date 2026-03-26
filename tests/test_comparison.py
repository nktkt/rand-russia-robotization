"""Tests for comparative analysis."""
import pytest
from rand_robotization.comparison import *

class TestComparison:
    def test_profiles_exist(self):
        assert "russia" in COUNTRY_PROFILES
        assert "united_states" in COUNTRY_PROFILES
        assert "china" in COUNTRY_PROFILES

    def test_russia_replaces(self):
        assert COUNTRY_PROFILES["russia"].philosophy == "replace"

    def test_us_augments(self):
        assert COUNTRY_PROFILES["united_states"].philosophy == "augment"

    def test_compare(self):
        c = compare_countries("russia", "united_states")
        assert "philosophy" in c
        assert len(c["philosophy"]) == 2

    def test_divergences(self):
        divs = get_key_divergences()
        assert len(divs) >= 5
        assert any("REPLACE" in d for d in divs)

    def test_invalid_compare(self):
        assert compare_countries("russia", "mars") == {}
