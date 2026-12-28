from dataclasses import dataclass, field
import math
import random
import json

from oortfall.universe.star import Star, SpectralType
from oortfall.universe.star_generator import StarGenerator
from oortfall.universe.planet import Planet, PlanetType
from oortfall.universe.planet_generator import PlanetGenerator


@dataclass
class StarSystem:
    id: int
    name: str
    x: float
    y: float
    stars: list[Star] = field(default_factory=list)
    planets: list[Planet] = field(default_factory=list)

    def distance_to(self, other: 'StarSystem') -> float:
        dx = self.x - other.x
        dy = self.y - other.y

        return math.hypot(dx, dy)

    
@dataclass
class Galaxy:
    name: str
    seed: int
    systems: list[StarSystem] = field(default_factory=list)

    def generate_systems(self, count: int) -> None:
        rng = random.Random(self.seed)
        self.systems.clear()
        star_generator = StarGenerator(seed=self.seed)
        planet_generator = PlanetGenerator(seed=self.seed + 1)

        for i in range(count):
            system = StarSystem(id = i+1, name = f"SYS-{i + 1:03d}", x=rng.uniform(0, 100), y = rng.uniform(0,100))

            star = star_generator.generate_star(star_id=i +1, name=f"STAR-{i + 1:03d}")
            system.stars.append(star)
            system.planets = planet_generator.generate_planetary_system(star)
            self.systems.append(system)


    def find_nearest_systems(self, origin: StarSystem, count: int=5) -> list[StarSystem]:
        other_systems = [
            system 
            for system in self.systems
            if system.id != origin.id
        ]

        return sorted(other_systems, key=lambda system: origin.distance_to(system))[:count]


    def find_systems_in_range(self, origin: StarSystem, travel_range: float) -> list[StarSystem]:
        return [
            system for system in self.systems if system.id != origin.id and origin.distance_to(system) <= travel_range
        ]



    
    def find_starting_systems(self) -> list[StarSystem]:
        candidates = []

        for system in self.systems:
            has_suitable_star = any(
                star.spectral_type in (
                    SpectralType.G,
                    SpectralType.K,
                )
                for star in system.stars
            )

            has_rocky_planet = any(
                planet.planet_type == PlanetType.ROCKY
                for planet in system.planets
            )

            if has_suitable_star and has_rocky_planet:
                candidates.append(system)

        return candidates


    def select_starting_system(self) -> StarSystem:
        candidates = self.find_starting_systems()

        if not candidates:
            raise ValueError("No suitable starting systems found")

        rng = random.Random(self.seed + 2)

        return rng.choice(candidates)
    

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "seed": self.seed,
            "systems": [
                {
                    "id": system.id,
                    "name": system.name,
                    "x": system.x,
                    "y": system.y,
                    "stars": [
                        {
                            "id": star.id,
                            "name": star.name,
                            "spectral_type": star.spectral_type.value,
                            "mass": star.mass,
                            "radius": star.radius,
                            "luminosity": star.luminosity,
                            "temperature": star.temperature,
                        }
                        for star in system.stars
                    ],
                }
                for system in self.systems
            ],
        }



    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "seed": self.seed,
            "systems": [
                {
                    "id": system.id,
                    "name": system.name,
                    "x": system.x,
                    "y": system.y,
                    "stars": [
                        {
                            "id": star.id,
                            "name": star.name,
                            "spectral_type": star.spectral_type.value,
                            "mass": star.mass,
                            "radius": star.radius,
                            "luminosity": star.luminosity,
                            "temperature": star.temperature,
                        }
                        for star in system.stars
                    ],
                    "planets": [
                        {
                            "id": planet.id,
                            "name": planet.name,
                            "planet_type": planet.planet_type.value,
                            "mass": planet.mass,
                            "radius": planet.radius,
                            "orbital_distance": planet.orbital_distance,
                            "orbital_period": planet.orbital_period,
                            "equilibrium_temperature": planet.equilibrium_temperature,
                        }
                        for planet in system.planets
                    ],
                }
                for system in self.systems
            ],
        }



    def save_to_json(self, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=4)
