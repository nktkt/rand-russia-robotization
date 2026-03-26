"""Russian robotization institutions database (Tables 3.1 and 3.2).

Key institutions involved in the robotization of the Russian Armed Forces,
both pre-2012 legacy institutions and post-2012 new establishments.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Institution:
    name: str
    name_russian: str = ""
    established: Optional[int] = None
    leadership: str = ""
    function: str = ""
    era: str = "pre_2012"  # "pre_2012" or "post_2012"
    affiliation: str = ""  # "MoD", "civilian", "dual"

    def to_dict(self) -> dict:
        return {
            "name": self.name, "established": self.established,
            "leadership": self.leadership, "function": self.function,
            "era": self.era, "affiliation": self.affiliation,
        }


PRE_2012_INSTITUTIONS: List[Institution] = [
    Institution("Main Directorate of Information and Telecommunication Technologies of MoD",
                function="Design and integration of IT, telecommunication and computing in MoD",
                leadership="Lt. Gen. Oleg Maslennikov", era="pre_2012", affiliation="MoD"),
    Institution("Directorate of Prospective Multidisciplinary Research and Special Projects of MoD",
                established=2005, function="Procurement in nontraditional weapon systems area",
                leadership="Col. Sergei Pankov", era="pre_2012", affiliation="MoD"),
    Institution("924 State Center for Unmanned Aviation of MoD",
                established=1983, function="Readiness of UAVs, training personnel, testing",
                era="pre_2012", affiliation="MoD"),
    Institution("3rd TsNII MoD", established=1946,
                function="Leading institute for weapons development for Ground, Airborne, Railway Forces",
                leadership="Aleksandr Volkov", era="pre_2012", affiliation="MoD"),
    Institution("27th TsNII MoD", established=1974,
                function="Comprehensive IT research including automation and control systems",
                leadership="Col. Andrei Protasov", era="pre_2012", affiliation="MoD"),
    Institution("46th TsNII MoD", established=1977,
                function="Interbranch research on armament system; SAP and State Defense Order",
                leadership="Oleg Achasov", era="pre_2012", affiliation="MoD"),
    Institution("TsNII Robotics and Technical Cybernetics (TsNII RTK)",
                established=1968, function="Robots for special purposes and dual use",
                leadership="Aleksandr Lopota", era="pre_2012", affiliation="dual"),
    Institution("Bauman Moscow State Technical University Robotics Center",
                established=1981, function="Consolidate robotics efforts of Moscow universities and RAS",
                leadership="Igor Makarov", era="pre_2012", affiliation="civilian"),
    Institution("Skolkovo Institute of Science and Technology",
                established=2011, function="Research and tech with Center for Computational Science",
                leadership="Aleksandr Kuleshov", era="pre_2012", affiliation="civilian"),
]

POST_2012_INSTITUTIONS: List[Institution] = [
    Institution("Main Robotic Research, Development and Test Center of MoD",
                established=2012, function="Applied research, development and testing of military robotic systems",
                leadership="Col. Sergei Popov", era="post_2012", affiliation="MoD"),
    Institution("Directorate (UAV deployment system) of the General Staff",
                established=2013, function="Organize and coordinate equipping Armed Forces with unmanned vehicles",
                leadership="Maj. Gen. Aleksandr Novikov", era="post_2012", affiliation="MoD"),
    Institution("Main Directorate of Scientific Research and Technological Support (Innovative Research) of MoD",
                established=2014, function="Innovation policy implementation; prospective weapons and robotic systems",
                leadership="Maj. Gen. Andrei Goncharov", era="post_2012", affiliation="MoD"),
    Institution("National Center for Robotics Technologies (FPI)",
                established=2015, function="Development and production of robotic systems (military, dual, special)",
                leadership="Andrei Grigor'ev (FPI), Oleg Mart'yanov (robotic center)",
                era="post_2012", affiliation="MoD",
                name_russian="Fond perspektivnykh issledovanii"),
    Institution("Military Innovative Technopolis ERA",
                established=2018, function="Innovative infrastructure for R&D in breakthrough defense technologies",
                leadership="Lt. Gen. Vladimir Ivanovskiy", era="post_2012", affiliation="MoD"),
]

ALL_INSTITUTIONS = PRE_2012_INSTITUTIONS + POST_2012_INSTITUTIONS


def get_institutions_by_era(era: str) -> List[Institution]:
    return [i for i in ALL_INSTITUTIONS if i.era == era]
