"""Tests for institutions database."""
import pytest
from rand_robotization.institutions import *

class TestInstitutions:
    def test_pre_2012(self):
        pre = get_institutions_by_era("pre_2012")
        assert len(pre) >= 8

    def test_post_2012(self):
        post = get_institutions_by_era("post_2012")
        assert len(post) >= 4

    def test_era_link(self):
        technopolis = [i for i in ALL_INSTITUTIONS if "Technopolis" in i.name]
        assert len(technopolis) == 1
        assert technopolis[0].era == "post_2012"
        assert technopolis[0].established == 2018
