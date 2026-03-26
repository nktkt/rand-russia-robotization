"""Tests for innovation assessment framework."""
import pytest
from rand_robotization.framework import *

class TestFramework:
    def test_all_factors_present(self):
        analysis = create_analysis()
        assert len(analysis.assessments) == 5

    def test_input_factors(self):
        analysis = create_analysis()
        inputs = analysis.get_input_factors()
        assert len(inputs) == 3
        names = [a.factor for a in inputs]
        assert "Human Capital" in names
        assert "Resources" in names
        assert "Hardware" in names

    def test_innovation_processes(self):
        analysis = create_analysis()
        procs = analysis.get_innovation_processes()
        assert len(procs) == 2

    def test_overall_score_negative(self):
        analysis = create_analysis()
        s, w, net = analysis.compute_overall_score()
        assert w > s  # Report concludes odds are stacked against
        assert net < 0

    def test_summary_generation(self):
        analysis = create_analysis()
        summary = analysis.generate_summary()
        assert "INPUT FACTORS" in summary
        assert "INNOVATION PROCESSES" in summary
        assert "Unfavorable" in summary

    def test_each_factor_has_data(self):
        for a in FRAMEWORK_ASSESSMENTS:
            assert a.factor
            assert a.component in ("input_factors", "innovation_process")
            assert a.strengths or a.weaknesses

    def test_sanctions_impact_documented(self):
        for a in FRAMEWORK_ASSESSMENTS:
            assert a.sanctions_impact, f"Missing sanctions impact for {a.factor}"
