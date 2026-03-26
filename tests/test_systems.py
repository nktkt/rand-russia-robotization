"""Tests for unmanned systems database."""
import pytest
from rand_robotization.systems import *

class TestDatabase:
    def test_all_systems_populated(self):
        assert len(ALL_SYSTEMS) > 10

    def test_uav_count(self):
        assert len(RUSSIAN_UAVS) >= 7

    def test_ugv_count(self):
        assert len(RUSSIAN_UGVS) >= 5

    def test_umv_count(self):
        assert len(RUSSIAN_UMVS) >= 4

class TestFilters:
    def test_by_domain(self):
        aerial = get_systems_by_domain(Domain.AERIAL)
        assert all(s.domain == Domain.AERIAL for s in aerial)
        assert len(aerial) == len(RUSSIAN_UAVS)

    def test_by_status(self):
        active = get_systems_by_status(SystemStatus.IN_SERVICE)
        assert all(s.status == SystemStatus.IN_SERVICE for s in active)
        assert len(active) >= 4

    def test_deployed(self):
        deployed = get_deployed_systems()
        assert all(s.deployments for s in deployed)

    def test_search(self):
        results = search_systems("orlan")
        assert any("Orlan" in s.name for s in results)

    def test_search_by_mission(self):
        results = search_systems("reconnaissance")
        assert len(results) > 3

    def test_search_empty(self):
        assert search_systems("nonexistent_xyz") == []

class TestSystemData:
    def test_orlan_specs(self):
        orlan = [s for s in ALL_SYSTEMS if s.name == "Orlan-10"][0]
        assert orlan.specs.weight_kg == 16
        assert orlan.specs.endurance_hours == 14
        assert orlan.year_in_service == 2010
        assert "Ukraine" in orlan.deployments

    def test_uran9_negative_assessment(self):
        uran = [s for s in ALL_SYSTEMS if s.name == "Uran-9"][0]
        assert "negative" in uran.notes.lower() or "negative" in str(uran.deployments).lower()

    def test_to_dict(self):
        d = ALL_SYSTEMS[0].to_dict()
        assert "name" in d and "domain" in d
