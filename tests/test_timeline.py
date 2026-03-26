"""Tests for timeline analysis."""
import pytest
from rand_robotization.timeline import *

class TestTimeline:
    def test_events_exist(self):
        assert len(TIMELINE) > 20

    def test_chronological(self):
        years = [e.year for e in TIMELINE]
        assert years == sorted(years)

    def test_categories(self):
        cats = {e.category for e in TIMELINE}
        assert "policy" in cats
        assert "conflict" in cats
        assert "system" in cats
        assert "institution" in cats
        assert "sanction" in cats

    def test_filter_by_category(self):
        policies = get_events_by_category("policy")
        assert all(e.category == "policy" for e in policies)
        assert len(policies) >= 7

    def test_filter_by_range(self):
        events = get_events_in_range(2014, 2022)
        assert all(2014 <= e.year <= 2022 for e in events)

    def test_key_event_2022(self):
        events_2022 = get_events_in_range(2022, 2022)
        descriptions = " ".join(e.description for e in events_2022)
        assert "Ukraine" in descriptions or "invasion" in descriptions
