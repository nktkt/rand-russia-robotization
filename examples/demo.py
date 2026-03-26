"""Demo: Explore the RAND Russia Robotization analysis."""
from rand_robotization.systems import *
from rand_robotization.institutions import *
from rand_robotization.framework import create_analysis
from rand_robotization.timeline import TIMELINE, get_events_by_category
from rand_robotization.comparison import COUNTRY_PROFILES, get_key_divergences, compare_countries
from rand_robotization.recommendations import RECOMMENDATIONS, get_recommendations_by_priority

def main():
    print("=" * 70)
    print("RAND RRA1233-5: Russia's Robotization of the Armed Forces")
    print("Marcinek & Han, RAND Corporation, 2023")
    print("=" * 70)

    print(f"\n--- Unmanned Systems Database ---")
    print(f"Total systems: {len(ALL_SYSTEMS)}")
    print(f"  UAVs: {len(RUSSIAN_UAVS)}")
    print(f"  UGVs: {len(RUSSIAN_UGVS)}")
    print(f"  UMVs: {len(RUSSIAN_UMVS)}")
    print(f"  In service: {len(get_systems_by_status(SystemStatus.IN_SERVICE))}")
    print(f"  Combat-deployed: {len(get_deployed_systems())}")

    print(f"\n--- Key UAVs ---")
    for s in RUSSIAN_UAVS[:3]:
        specs = f"{s.specs.weight_kg}kg, {s.specs.endurance_hours}h" if s.specs.weight_kg else "N/A"
        print(f"  {s.name} ({s.manufacturer}): {s.status.value}, specs: {specs}")

    print(f"\n--- Institutions ---")
    print(f"  Pre-2012: {len(get_institutions_by_era('pre_2012'))}")
    print(f"  Post-2012: {len(get_institutions_by_era('post_2012'))}")

    print(f"\n--- Innovation Framework Assessment ---")
    analysis = create_analysis()
    print(analysis.generate_summary())

    print(f"\n--- Key Timeline Events ---")
    for e in get_events_by_category("conflict"):
        print(f"  {e.year}: {e.description}")

    print(f"\n--- Russia vs US: Key Divergences ---")
    for d in get_key_divergences()[:3]:
        print(f"  - {d}")

    print(f"\n--- Policy Recommendations (High Priority) ---")
    for r in get_recommendations_by_priority("high"):
        print(f"  [{r.category}] {r.title}")

    print("\n" + "=" * 70)
    print("Analysis complete.")

if __name__ == "__main__":
    main()
