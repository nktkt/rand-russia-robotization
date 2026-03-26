# RAND RRA1233-5: Russia's Robotization of the Armed Forces - Analysis Toolkit

Structured Python implementation of the analytical framework and knowledge base from:

> Marcinek, K. & Han, E. (2023). *Russia's Asymmetric Response to 21st Century Strategic Competition: Robotization of the Armed Forces*. RAND Corporation, RR-A1233-5.

## What This Implements

This toolkit codifies the report's data, frameworks, and analysis into queryable Python modules:

| Module | Report Source | Contents |
|--------|-------------|----------|
| `systems.py` | Tables 3.3, 3.4 | 16 Russian UAV/UGV/UMV systems with specs, status, deployments |
| `institutions.py` | Tables 3.1, 3.2 | 14 institutions (pre/post-2012) involved in robotization |
| `framework.py` | Tables 4.1-4.7 | Innovation-system assessment: 5 factors, strengths/weaknesses, sanctions impact |
| `timeline.py` | Chapters 1-3 | 25+ chronological events (1931-2022): policy, conflict, systems, sanctions |
| `comparison.py` | Chapter 5 | Russia vs US vs China: philosophy, autonomy, innovation model |
| `recommendations.py` | Chapter 5 | 7 policy recommendations with priority and category |

## Key Findings (from the report)

- Russia seeks to **replace** soldiers with robots (vs US approach to **augment**)
- Russia may accept **higher levels of lethal machine autonomy** than the US
- **Innovation framework assessment: 9 strengths vs 15 weaknesses (net: -6)**
- Target of 30% robotic weapons by 2025 is "nearly impossible"
- Even limited success could have "very serious ramifications"

## Installation

```bash
pip install -e ".[dev]"
```

## Usage

```python
from rand_robotization.systems import get_systems_by_domain, Domain, search_systems
from rand_robotization.framework import create_analysis

# Query systems
uavs = get_systems_by_domain(Domain.AERIAL)
orlan = search_systems("orlan")[0]
print(f"{orlan.name}: {orlan.specs.endurance_hours}h endurance")

# Run innovation assessment
analysis = create_analysis()
print(analysis.generate_summary())
```

## Testing

```bash
pytest tests/ -v  # 39 tests
```

## Disclaimer

This is a structured data implementation of a publicly available RAND Corporation report for research and educational purposes. It is not affiliated with RAND. The original report is available at [rand.org/t/RRA1233-5](https://www.rand.org/pubs/research_reports/RRA1233-5.html).

## License

MIT (code only; the underlying analysis and data are from the RAND report, published under RAND's terms).
