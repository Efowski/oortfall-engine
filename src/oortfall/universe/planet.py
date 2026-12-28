import random
from dataclasses import dataclass
from enum import Enum


class PlanetType(Enum):
    ROCKY = 'rocky'
    GAS_GIANT = 'gas_giant'
    ICE_GIANT = 'ice_giant'
    DWARF = 'dwarf'


@dataclass
class Planet:
    id: int
    name: str
    planet_type: PlanetType | None = None
    mass: float | None = None
    radius: float | None = None

    orbital_distance: float | None = None
    orbital_period: float | None = None

    equilibrium_temperature: float | None = None