"""Russian unmanned systems database (Tables 3.3 and 3.4 from the report).

Catalogs UAVs, UGVs, and UMVs with specifications, status, manufacturer,
missions, and deployment history.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class Domain(Enum):
    AERIAL = "aerial"
    GROUND = "ground"
    MARITIME = "maritime"


class SystemStatus(Enum):
    IN_SERVICE = "in_service"
    IN_DEVELOPMENT = "in_development"
    PROTOTYPE = "prototype"
    CONCEPT = "concept"
    CANCELLED = "cancelled"


class AutonomyLevel(Enum):
    REMOTE_CONTROLLED = "remote_controlled"
    SEMI_AUTONOMOUS = "semi_autonomous"
    SUPERVISED_AUTONOMOUS = "supervised_autonomous"
    FULLY_AUTONOMOUS = "fully_autonomous"
    UNKNOWN = "unknown"


@dataclass
class SystemSpecs:
    weight_kg: Optional[float] = None
    max_speed_kmh: Optional[float] = None
    range_km: Optional[float] = None
    endurance_hours: Optional[float] = None
    payload_kg: Optional[float] = None
    control_range_km: Optional[float] = None
    armament: List[str] = field(default_factory=list)
    sensors: List[str] = field(default_factory=list)
    armor_class: Optional[int] = None


@dataclass
class UnmannedSystem:
    name: str
    designation: str = ""
    domain: Domain = Domain.AERIAL
    status: SystemStatus = SystemStatus.IN_DEVELOPMENT
    autonomy: AutonomyLevel = AutonomyLevel.REMOTE_CONTROLLED
    manufacturer: str = ""
    year_initiated: Optional[int] = None
    year_in_service: Optional[int] = None
    specs: SystemSpecs = field(default_factory=SystemSpecs)
    missions: List[str] = field(default_factory=list)
    deployments: List[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict:
        return {
            "name": self.name, "designation": self.designation,
            "domain": self.domain.value, "status": self.status.value,
            "autonomy": self.autonomy.value, "manufacturer": self.manufacturer,
            "year_initiated": self.year_initiated,
            "year_in_service": self.year_in_service,
            "missions": self.missions, "deployments": self.deployments,
        }


# ---- Preloaded database from Tables 3.3 and 3.4 ----

RUSSIAN_UAVS: List[UnmannedSystem] = [
    UnmannedSystem(
        name="Eleron-3", designation="ENICS", domain=Domain.AERIAL,
        status=SystemStatus.IN_SERVICE, autonomy=AutonomyLevel.REMOTE_CONTROLLED,
        manufacturer="ENICS", specs=SystemSpecs(weight_kg=4.3, endurance_hours=2, range_km=25),
        missions=["aerial reconnaissance", "target designation"],
        deployments=["Ukraine", "Syria"],
    ),
    UnmannedSystem(
        name="Orlan-10", designation="STC", domain=Domain.AERIAL,
        status=SystemStatus.IN_SERVICE, autonomy=AutonomyLevel.SEMI_AUTONOMOUS,
        manufacturer="Special Technology Center (STC)", year_in_service=2010,
        specs=SystemSpecs(weight_kg=16, endurance_hours=14, range_km=120, payload_kg=5),
        missions=["aerial optical reconnaissance", "radio electronic reconnaissance",
                   "target designation", "GPS/cellular jamming"],
        deployments=["Ukraine", "Syria"],
    ),
    UnmannedSystem(
        name="Forpost", designation="IAI Searcher Mk II", domain=Domain.AERIAL,
        status=SystemStatus.IN_SERVICE, manufacturer="IAI / UZGA",
        year_in_service=2014,
        specs=SystemSpecs(weight_kg=450, endurance_hours=17.5, range_km=200, payload_kg=100),
        missions=["aerial ISR", "target designation"],
        deployments=["Ukraine", "Syria"],
    ),
    UnmannedSystem(
        name="Orion/Inokhodec", designation="Kronshtadt", domain=Domain.AERIAL,
        status=SystemStatus.IN_SERVICE, manufacturer="Kronshtadt",
        year_initiated=2011, year_in_service=2020,
        specs=SystemSpecs(weight_kg=1200, endurance_hours=24, range_km=300, payload_kg=200),
        missions=["aerial ISR", "target acquisition", "strike", "signals intelligence"],
        deployments=["Syria"], notes="First Russian-produced armed MALE UAV",
    ),
    UnmannedSystem(
        name="Altius/Altair", designation="UZGA / OKB Sokol", domain=Domain.AERIAL,
        status=SystemStatus.IN_DEVELOPMENT, manufacturer="UZGA",
        year_initiated=2011,
        specs=SystemSpecs(weight_kg=7000, endurance_hours=48, range_km=10000, payload_kg=1000),
        missions=["satellite communications", "Grom guided bombs"],
        notes="MALE UAV, expected autonomous operation capability",
    ),
    UnmannedSystem(
        name="S-70 Okhotnik-B", designation="Sukhoi", domain=Domain.AERIAL,
        status=SystemStatus.IN_DEVELOPMENT, manufacturer="Sukhoi",
        year_initiated=2012,
        specs=SystemSpecs(weight_kg=22000, payload_kg=2000),
        missions=["loyal wingman to Su-57", "stealth strike"],
        notes="Heavy UCAV, stealth, expected 2024-2025 service entry",
    ),
    UnmannedSystem(
        name="Korsar", designation="KB Luch", domain=Domain.AERIAL,
        status=SystemStatus.IN_DEVELOPMENT, manufacturer="KB Luch",
        year_initiated=2009,
        specs=SystemSpecs(weight_kg=250, endurance_hours=10, range_km=160, payload_kg=40),
        missions=["day/night ISR", "artillery fire adjustment"],
    ),
]

RUSSIAN_UGVS: List[UnmannedSystem] = [
    UnmannedSystem(
        name="Uran-9", domain=Domain.GROUND,
        status=SystemStatus.IN_SERVICE, manufacturer="Kalashnikov",
        year_in_service=2019, autonomy=AutonomyLevel.REMOTE_CONTROLLED,
        specs=SystemSpecs(weight_kg=11000, max_speed_kmh=30, control_range_km=3,
                          endurance_hours=6, armor_class=5,
                          armament=["30mm 2A72 cannon", "7.62mm MG", "Ataka ATGM",
                                    "Shmel thermobaric rockets"]),
        missions=["reconnaissance", "fire support"],
        deployments=["Syria (negative assessment)"],
        notes="Tested in Syria; MoD reported flaws in all subsystems",
    ),
    UnmannedSystem(
        name="Nerekhta", domain=Domain.GROUND,
        status=SystemStatus.IN_DEVELOPMENT,
        manufacturer="Zavod Degtyareva / VNII Signal / Rostec / FPI",
        specs=SystemSpecs(weight_kg=1000, max_speed_kmh=32, control_range_km=3,
                          armor_class=5,
                          armament=["12.7mm Kord MG", "7.62mm PKTM MG", "AG-30M grenade launcher"]),
        missions=["fire support", "reconnaissance", "artillery adjustment", "delivery"],
        deployments=["Syria (tests)"],
    ),
    UnmannedSystem(
        name="Platforma-M", domain=Domain.GROUND,
        status=SystemStatus.IN_SERVICE, manufacturer="NITI Progress",
        specs=SystemSpecs(weight_kg=1200, max_speed_kmh=12, control_range_km=1.5,
                          endurance_hours=10, armor_class=3,
                          armament=["RPG-26", "7.62mm PKTM", "AG-30M", "Kornet ATGM"]),
        missions=["ISR", "mine detection", "fire support"],
        deployments=["Syria (tests)"],
    ),
    UnmannedSystem(
        name="Soratnik", domain=Domain.GROUND,
        status=SystemStatus.IN_DEVELOPMENT, manufacturer="Kalashnikov",
        specs=SystemSpecs(weight_kg=7000, max_speed_kmh=40, control_range_km=10,
                          range_km=400,
                          armament=["7.62mm MG", "12.7mm MG", "AG-17A grenade launcher",
                                    "Kornet ATGM"]),
        missions=["reconnaissance", "combat support", "patrol"],
        deployments=["Syria (tests)"],
    ),
    UnmannedSystem(
        name="Udar", domain=Domain.GROUND,
        status=SystemStatus.IN_DEVELOPMENT,
        manufacturer="VNII Signal/Rostec (based on BMP-3)",
        specs=SystemSpecs(weight_kg=14700, max_speed_kmh=30, control_range_km=10,
                          range_km=600,
                          armament=["30mm 2A72 cannon", "7.62mm MG", "Kornet ATGM"]),
        missions=["reconnaissance", "surveillance", "combat", "demining", "logistics"],
        notes="Future autonomous driving capability planned",
    ),
]

RUSSIAN_UMVS: List[UnmannedSystem] = [
    UnmannedSystem(
        name="Poseidon", domain=Domain.MARITIME,
        status=SystemStatus.IN_DEVELOPMENT,
        notes="Nuclear-powered, nuclear-armed UUV; strategic weapon, not part of robotization program",
    ),
    UnmannedSystem(
        name="Vityaz-D", domain=Domain.MARITIME,
        status=SystemStatus.PROTOTYPE, manufacturer="FPI / CKB MT Rubin",
        notes="Reached Mariana Trench bottom in May 2020; autonomous deep-sea UUV",
    ),
    UnmannedSystem(
        name="Galtel", domain=Domain.MARITIME,
        status=SystemStatus.PROTOTYPE, manufacturer="Russian Academy of Science",
        specs=SystemSpecs(endurance_hours=24, range_km=96),
        missions=["seabed mapping", "mine detection"],
        deployments=["Syria (Tartus coast)"],
        notes="Autonomous navigation, obstacle avoidance",
    ),
    UnmannedSystem(
        name="Surrogat", domain=Domain.MARITIME,
        status=SystemStatus.IN_DEVELOPMENT, manufacturer="CKB MT Rubin",
        notes="UUV simulating nuclear/nonnuclear submarines for training; depth 600m, speed 24 knots",
    ),
]

ALL_SYSTEMS = RUSSIAN_UAVS + RUSSIAN_UGVS + RUSSIAN_UMVS


def get_systems_by_domain(domain: Domain) -> List[UnmannedSystem]:
    return [s for s in ALL_SYSTEMS if s.domain == domain]


def get_systems_by_status(status: SystemStatus) -> List[UnmannedSystem]:
    return [s for s in ALL_SYSTEMS if s.status == status]


def get_deployed_systems() -> List[UnmannedSystem]:
    return [s for s in ALL_SYSTEMS if s.deployments]


def search_systems(query: str) -> List[UnmannedSystem]:
    q = query.lower()
    return [s for s in ALL_SYSTEMS
            if q in s.name.lower() or q in s.manufacturer.lower()
            or q in s.notes.lower() or any(q in m.lower() for m in s.missions)]
