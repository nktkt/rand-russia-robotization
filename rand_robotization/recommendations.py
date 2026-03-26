"""Policy recommendations from the report's conclusions (Chapter 5)."""

from dataclasses import dataclass
from typing import List


@dataclass
class PolicyRecommendation:
    title: str
    description: str
    target_audience: str  # "US_government", "intelligence", "allies", "research"
    priority: str  # "high", "medium", "low"
    category: str  # "sanctions", "counter-drone", "intelligence", "research", "diplomacy"


RECOMMENDATIONS: List[PolicyRecommendation] = [
    PolicyRecommendation(
        "Enforce brain drain acceleration policies",
        "Immigration policies that increase the rate of brain drain from Russia, "
        "attracting top AI and robotics talent to Western countries",
        "US_government", "high", "sanctions",
    ),
    PolicyRecommendation(
        "Enforce export controls limiting qualitative development",
        "Strict enforcement of export controls that limits the development and "
        "production of qualitatively new robotic capabilities, especially in "
        "semiconductors and electronic components",
        "US_government", "high", "sanctions",
    ),
    PolicyRecommendation(
        "Expand sanctions enforcement to third parties",
        "Seek to expand enforcement of sanctions and export controls to third "
        "parties, especially China and Southeast Asian countries",
        "US_government", "high", "sanctions",
    ),
    PolicyRecommendation(
        "Limit joint AI/robotics research with Russian counterparts",
        "Work with allies and partners to limit joint research and development "
        "of AI and robotics technologies between Russian researchers and "
        "Western counterparts, particularly dual-use technologies",
        "allies", "medium", "diplomacy",
    ),
    PolicyRecommendation(
        "Study Russia's covert supply chain toolkit",
        "Russia could employ cyber theft, industrial espionage, and covert "
        "supply chains (going back to Soviet toolkit) to access necessary "
        "software and hardware; this should be extensively studied",
        "intelligence", "high", "intelligence",
    ),
    PolicyRecommendation(
        "Research windows of opportunity for Russian robotic deployment",
        "More research is needed to understand where Russia could see "
        "potential windows of opportunity to employ resulting technologies; "
        "elimination could entail sharing counter-drone capabilities",
        "research", "medium", "counter-drone",
    ),
    PolicyRecommendation(
        "Share counter-drone capabilities with allies",
        "To hedge against Russian pockets of excellence in AI/robotics, "
        "share counter-drone capabilities with allies and partners",
        "allies", "medium", "counter-drone",
    ),
]


def get_recommendations_by_priority(priority: str) -> List[PolicyRecommendation]:
    return [r for r in RECOMMENDATIONS if r.priority == priority]


def get_recommendations_by_category(category: str) -> List[PolicyRecommendation]:
    return [r for r in RECOMMENDATIONS if r.category == category]
