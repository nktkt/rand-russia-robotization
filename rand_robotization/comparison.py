"""Comparative analysis: Russia vs US approaches to military robotization.

Key divergences identified in the report:
- Replace vs Augment philosophy
- Autonomy willingness
- Ground robots emphasis
- Innovation ecosystem structure
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class CountryProfile:
    name: str
    philosophy: str  # "replace" or "augment"
    autonomy_stance: str
    ground_robot_emphasis: str  # "high", "moderate", "low"
    uav_maturity: str  # "advanced", "developing", "lagging"
    innovation_model: str  # "private_sector", "state_directed", "mixed"
    semiconductor_capability: str
    ai_research_rank: str
    key_strengths: List[str] = field(default_factory=list)
    key_weaknesses: List[str] = field(default_factory=list)


COUNTRY_PROFILES: Dict[str, CountryProfile] = {
    "russia": CountryProfile(
        name="Russian Federation",
        philosophy="replace",
        autonomy_stance="Willing to accept higher autonomy; less binding societal constraints on lethal autonomy",
        ground_robot_emphasis="high",
        uav_maturity="developing",
        innovation_model="state_directed",
        semiconductor_capability="65nm (Mikron); decade behind global frontier",
        ai_research_rank="Minor (ranked ~15th globally by publications, but growing)",
        key_strengths=["Favorable 20-29 demographics", "Strong STEM secondary education",
                       "Government prioritization", "Air-jet engine expertise",
                       "Historical ability to develop pockets of excellence"],
        key_weaknesses=["Brain drain", "Semiconductor gap", "Weak institutional environment",
                        "Corruption", "Sanctions/export controls", "Component import dependency"],
    ),
    "united_states": CountryProfile(
        name="United States of America",
        philosophy="augment",
        autonomy_stance="Human in the loop; 'appropriate levels of human judgment' (DoD Directive 3000.09)",
        ground_robot_emphasis="moderate",
        uav_maturity="advanced",
        innovation_model="private_sector",
        semiconductor_capability="3-5nm (leading edge via Intel, partnerships with TSMC)",
        ai_research_rank="1st globally",
        key_strengths=["Dominant AI research ecosystem", "Leading semiconductor access",
                       "Deep private sector innovation", "Extensive combat drone experience",
                       "Largest military R&D budget"],
        key_weaknesses=["Ethical constraints on autonomy may slow deployment",
                        "Bureaucratic acquisition process", "Reliance on complex expensive platforms"],
    ),
    "china": CountryProfile(
        name="People's Republic of China",
        philosophy="mixed",
        autonomy_stance="Pursuing civil-military fusion; position on lethal autonomy evolving",
        ground_robot_emphasis="moderate",
        uav_maturity="advanced",
        innovation_model="mixed",
        semiconductor_capability="7-14nm (SMIC); rapidly investing but facing US export controls",
        ai_research_rank="2nd globally",
        key_strengths=["Massive investment in AI and semiconductors", "Civil-military fusion strategy",
                       "Large domestic drone industry (DJI)", "Scale of data and talent pool"],
        key_weaknesses=["US export controls on advanced chips",
                        "Quality of academic research still catching up at top tier"],
    ),
}


def compare_countries(country_a: str, country_b: str) -> Dict[str, dict]:
    """Generate a side-by-side comparison."""
    a = COUNTRY_PROFILES.get(country_a)
    b = COUNTRY_PROFILES.get(country_b)
    if not a or not b:
        return {}
    fields = ["philosophy", "autonomy_stance", "ground_robot_emphasis",
              "uav_maturity", "innovation_model", "semiconductor_capability"]
    comparison = {}
    for f in fields:
        comparison[f] = {a.name: getattr(a, f), b.name: getattr(b, f)}
    return comparison


def get_key_divergences() -> List[str]:
    """Key Russia-US divergences from the report."""
    return [
        "Russia seeks to REPLACE soldiers with robots; US seeks to AUGMENT them",
        "Russia appears more willing to delegate lethal autonomy to machines",
        "Russia places greater emphasis on ground combat robots than the US",
        "Russia's innovation is state-directed; US relies on private sector",
        "Russia lacks formal autonomy policy (no equivalent to DoD Directive 3000.09)",
        "Russia's approach to robotization is influenced by demographic decline and manpower shortages",
        "US third offset strategy explicitly keeps human in the loop; Russia's concept does not necessarily",
    ]
