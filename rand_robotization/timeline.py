"""Timeline analysis of Russian robotization milestones and policy documents."""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TimelineEvent:
    year: int
    description: str
    category: str  # "policy", "system", "conflict", "institution", "sanction"
    significance: str = ""

    def to_dict(self) -> dict:
        return {"year": self.year, "description": self.description,
                "category": self.category, "significance": self.significance}


TIMELINE: List[TimelineEvent] = [
    TimelineEvent(1931, "T-26 teletank enters serial production", "system",
                  "First radio-guided armored vehicle for reconnaissance"),
    TimelineEvent(1997, "Pchela-1T ISR UAV enters service", "system"),
    TimelineEvent(2008, "Russo-Georgian War wake-up call", "conflict",
                  "Russia had only one 'Pchela' complex; Georgia had 40 Israeli drones"),
    TimelineEvent(2008, "MoD initiates 5B ruble drone development program", "policy"),
    TimelineEvent(2009, "Concept of Use of UAVs Through 2025 approved", "policy"),
    TimelineEvent(2009, "Russia buys Israeli drones (Bird-Eye 400, Searcher Mk II)", "system"),
    TimelineEvent(2010, "Concept of Robotization of Land and Maritime Weapons Through 2025", "policy"),
    TimelineEvent(2011, "MoD tenders for armed 1,000kg and 5,000kg drones", "policy"),
    TimelineEvent(2012, "Main Robotic R&D and Test Center of MoD established", "institution"),
    TimelineEvent(2012, "Comprehensive UAV Program Through 2025 approved", "policy"),
    TimelineEvent(2013, "UAV deployment directorate of General Staff established", "institution"),
    TimelineEvent(2014, "Concept of Use of Military Robotic Systems Through 2030", "policy"),
    TimelineEvent(2014, "Comprehensive Target Program: Robotization-2025 approved", "policy",
                  "Target: 30% robotic share of total weapons by 2025"),
    TimelineEvent(2014, "Annexation of Crimea; Western sanctions begin", "sanction"),
    TimelineEvent(2015, "FPI National Center for Robotics Technologies established", "institution"),
    TimelineEvent(2015, "Russia intervenes in Syrian civil war", "conflict",
                  "First large-scale combat use of modern Russian drones"),
    TimelineEvent(2016, "30 UAV units formed across all branches and services", "system"),
    TimelineEvent(2017, "Putin proclaims 'whoever leads in AI will rule the world'", "policy"),
    TimelineEvent(2018, "Military Innovative Technopolis ERA established", "institution"),
    TimelineEvent(2018, "MoD initiates yearly AI conference", "institution"),
    TimelineEvent(2019, "National Strategy for AI Development Through 2030 adopted", "policy"),
    TimelineEvent(2019, "Uran-9 enters service (despite negative Syria assessment)", "system"),
    TimelineEvent(2020, "Orion becomes first Russian-produced armed MALE UAV in service", "system"),
    TimelineEvent(2020, "Nagorno-Karabakh War: Turkish/Israeli drones devastate Armenian forces", "conflict",
                  "Key lesson: cheap drones overwhelm Russian-made air defenses"),
    TimelineEvent(2021, "MoD announces 20 Uran-9s for first experimental robotic unit", "system"),
    TimelineEvent(2022, "Full-scale invasion of Ukraine (February 24)", "conflict",
                  "Exposed mismatch between maximalist objectives and conventional military potential"),
    TimelineEvent(2022, "Massive Western sanctions and export controls imposed", "sanction",
                  "TSMC, Intel, Nvidia cut off Russia; semiconductor stockpiles limited"),
    TimelineEvent(2022, "50,000-100,000 IT specialists leave Russia", "sanction",
                  "Accelerated brain drain in first month of war"),
]


def get_events_by_category(category: str) -> List[TimelineEvent]:
    return [e for e in TIMELINE if e.category == category]


def get_events_in_range(start: int, end: int) -> List[TimelineEvent]:
    return [e for e in TIMELINE if start <= e.year <= end]


def get_policy_milestones() -> List[TimelineEvent]:
    return get_events_by_category("policy")
