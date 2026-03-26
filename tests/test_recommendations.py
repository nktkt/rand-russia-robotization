"""Tests for policy recommendations."""
import pytest
from rand_robotization.recommendations import *

class TestRecommendations:
    def test_count(self):
        assert len(RECOMMENDATIONS) >= 7

    def test_high_priority(self):
        high = get_recommendations_by_priority("high")
        assert len(high) >= 3

    def test_sanctions_category(self):
        sanctions = get_recommendations_by_category("sanctions")
        assert len(sanctions) >= 2

    def test_all_have_fields(self):
        for r in RECOMMENDATIONS:
            assert r.title
            assert r.description
            assert r.target_audience
            assert r.priority in ("high", "medium", "low")
