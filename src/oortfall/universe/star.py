from dataclasses import dataclass
from enum import Enum


class SpectralType(Enum):
    O = 'O'
    A = 'A'
    B = 'B'
    F = 'F'
    G = 'G'
    K = 'K'
    M = 'M'

@dataclass
class Star:
    id: int
    name: str
    spectral_type: SpectralType | None = None

    # Physical properties
    mass: float | None = None
    radius: float | None = None
    temperature: float | None = None
    luminosity: float | None = None

    # Stellar characteristics
    metallicity: float | None = None
    age: float | None = None
    surface_gravity: float | None = None
    rotation_velocity: float | None = None

    # Catalog information
    catalog_id: str | None = None
    catalog_source: str | None = None


