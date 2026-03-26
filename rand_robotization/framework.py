"""Innovation-system analytical framework (Chapter 4, Tables 4.1-4.7).

Implements the RAND framework for assessing Russia's ability to deliver
on its robotization vision. The framework analyzes:
  Input Factors: Human Capital, Resources, Hardware
  Innovation Processes: Algorithms/Data/Networks, Institutions/Environment

Each factor has strengths and weaknesses; the overall assessment
determines the likelihood of achieving robotization goals.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Tuple


class AssessmentRating(Enum):
    STRONG = "strong"
    MODERATE = "moderate"
    WEAK = "weak"
    MIXED = "mixed"
    UNKNOWN = "unknown"


@dataclass
class FactorAssessment:
    """Assessment of a single innovation factor."""
    factor: str
    component: str  # "input_factors" or "innovation_process"
    strengths: List[str] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)
    overall: AssessmentRating = AssessmentRating.MIXED
    sanctions_impact: str = ""
    outlook: str = ""

    @property
    def strength_count(self) -> int:
        return len(self.strengths)

    @property
    def weakness_count(self) -> int:
        return len(self.weaknesses)

    @property
    def net_assessment(self) -> int:
        return self.strength_count - self.weakness_count


# ---- Preloaded framework data from Tables 4.2-4.7 ----

FRAMEWORK_ASSESSMENTS: List[FactorAssessment] = [
    FactorAssessment(
        factor="Human Capital", component="input_factors",
        strengths=[
            "Favorable demographic trend in the 20-29 age cohort",
            "Relatively strong secondary education programs for math and science",
            "Government focus on education and upgrading in AI and robotics",
        ],
        weaknesses=[
            "Worsening overall demographic trend, especially in 30-39 age cohort",
            "Relatively weak tertiary education",
            "Brain drain",
            "Lack of skilled professionals in military robotics and AI",
        ],
        overall=AssessmentRating.MIXED,
        sanctions_impact="Brain drain likely accelerated post-2022; 50,000-100,000 IT specialists left in first month of war",
    ),
    FactorAssessment(
        factor="Resources", component="input_factors",
        strengths=["Low debt"],
        weaknesses=[
            "Weak economic growth that might be crippled by sanctions; expected to fall behind US and China",
            "Limited resources for military R&D",
        ],
        overall=AssessmentRating.WEAK,
        sanctions_impact="GDP forecasted to fall 11.2% in 2022; AI budget cut from 125B to 27.7B rubles",
    ),
    FactorAssessment(
        factor="Hardware", component="input_factors",
        strengths=[
            "Historical record of evading sanction and export-control measures",
            "Traditional strength in air-jet engines",
        ],
        weaknesses=[
            "Significant gap in semiconductor technology (Mikron at 65nm vs TSMC at 5nm)",
            "Reliance on foreign manufacturers for electric and piston UAV engines and electronic components",
        ],
        overall=AssessmentRating.WEAK,
        sanctions_impact="TSMC, Intel, Nvidia, AMD cut off Russia; up to 80% of UAV components are imported",
    ),
    FactorAssessment(
        factor="Algorithms, Data, and Innovation Networks", component="innovation_process",
        strengths=[
            "Widespread adoption of key technologies (cloud, mobile, IoT, digital payments)",
        ],
        weaknesses=[
            "Relatively slow growth in AI academic research",
            "Low number of top-level publications",
            "Sparse domestic and international collaboration networks, likely to suffer further deterioration",
            "Low level of collaboration between industry and academia",
        ],
        overall=AssessmentRating.WEAK,
        sanctions_impact="International collaboration likely terminated; Yandex ranked 12th globally in AI but isolated from Russian universities",
    ),
    FactorAssessment(
        factor="Institutions and the Innovation Environment", component="innovation_process",
        strengths=[
            "Improving quality of IT infrastructure",
            "Government support and prioritization",
        ],
        weaknesses=[
            "High levels of corruption (CPI score ~29 vs US ~67)",
            "Low quality of domestic institutions",
            "Limited resources and opportunities for collaborations and funding",
        ],
        overall=AssessmentRating.WEAK,
        sanctions_impact="Sanctions exacerbate existing institutional weakness; foreign partnerships curtailed",
    ),
]


@dataclass
class FrameworkAnalysis:
    """Complete innovation-system analysis."""
    assessments: List[FactorAssessment] = field(default_factory=lambda: FRAMEWORK_ASSESSMENTS.copy())
    time_horizon: str = "mid-2030s"
    overall_outlook: str = ""

    def get_input_factors(self) -> List[FactorAssessment]:
        return [a for a in self.assessments if a.component == "input_factors"]

    def get_innovation_processes(self) -> List[FactorAssessment]:
        return [a for a in self.assessments if a.component == "innovation_process"]

    def compute_overall_score(self) -> Tuple[int, int, int]:
        """Returns (total_strengths, total_weaknesses, net)."""
        s = sum(a.strength_count for a in self.assessments)
        w = sum(a.weakness_count for a in self.assessments)
        return s, w, s - w

    def generate_summary(self) -> str:
        s, w, net = self.compute_overall_score()
        lines = [
            f"Innovation System Assessment (Horizon: {self.time_horizon})",
            f"Total Strengths: {s}, Total Weaknesses: {w}, Net: {net}",
            "",
            "INPUT FACTORS:",
        ]
        for a in self.get_input_factors():
            lines.append(f"  {a.factor}: {a.overall.value} ({a.strength_count}S / {a.weakness_count}W)")
        lines.append("\nINNOVATION PROCESSES:")
        for a in self.get_innovation_processes():
            lines.append(f"  {a.factor}: {a.overall.value} ({a.strength_count}S / {a.weakness_count}W)")
        lines.append(f"\nOverall: {'Unfavorable' if net < 0 else 'Favorable'} for achieving robotization goals")
        return "\n".join(lines)


def create_analysis() -> FrameworkAnalysis:
    """Create a new framework analysis with default data."""
    return FrameworkAnalysis(
        overall_outlook="The odds are stacked against Russian robotization ambitions. "
        "Even limited success could have serious ramifications."
    )
