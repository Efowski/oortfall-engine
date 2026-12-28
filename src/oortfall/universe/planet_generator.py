import random
import math

from oortfall.universe.planet import PlanetType, Planet
from oortfall.universe.star import Star


PLANETARY_MASS_RANGES = {
    PlanetType.DWARF: (0.0001, 0.03),
    PlanetType.ROCKY: (0.03, 10.0),
    PlanetType.ICE_GIANT: (10.0, 50.0),
    PlanetType.GAS_GIANT:(50.0, 4000.0), 
}


class PlanetGenerator:
    def __init__(self, seed: int):
        self.rng = random.Random(seed)

    def random_planet_type(self) -> PlanetType:
        planet_types = [
            PlanetType.ROCKY,
            PlanetType.GAS_GIANT,
            PlanetType.ICE_GIANT, 
            PlanetType.DWARF,
        ]
        return self.rng.choice(planet_types)


    
    def generate_planet(
        self,
        planet_id: int,
        name: str,
        star: Star,
        planet_type: PlanetType | None = None,
            ) -> Planet:

        if planet_type is None:
            planet_type = self.random_planet_type()

        mass = self.random_mass(planet_type)
        radius = self.calculate_radius(mass, planet_type)

        orbital_distance = self.random_orbital_distance()

        orbital_period = self.calculate_orbital_period(
            orbital_distance,
            star.mass,
        )

        equilibrium_temperature = (
            self.calculate_equilibrium_temperature(
                star.luminosity,
                orbital_distance,
            )
        )

        return Planet(
            id=planet_id,
            name=name,
            planet_type=planet_type,
            mass=mass,
            radius=radius,
            orbital_distance=orbital_distance,
            orbital_period=orbital_period,
            equilibrium_temperature=equilibrium_temperature,
        )



    def random_mass(self, planet_type: PlanetType) -> float:
        min_mass, max_mass = PLANETARY_MASS_RANGES[planet_type]
        return self.rng.uniform(min_mass, max_mass)


    def calculate_radius(self, mass: float,  planet_type: PlanetType) -> float:
        if mass <= 0:
            raise ValueError('Planet mass must be positive')

        if planet_type == PlanetType.DWARF:
            return mass ** 0.33
        elif planet_type == PlanetType.ROCKY:
            return mass ** 0.27
        elif planet_type == PlanetType.ICE_GIANT:
            return 1.6 * mass ** 0.4
        elif planet_type == PlanetType.GAS_GIANT:
            return 11.2 * (mass / 317.83) ** 0.1

        raise ValueError("Unknown planet type")


    def random_orbital_distance(self, min_distance: float = 0.05, max_distance: float = 50.0) -> float:
        return math.exp(self.rng.uniform(math.log(min_distance), math.log(max_distance)))


    def calculate_orbital_period(self, orbital_distance: float, star_mass: float) -> float:
        if orbital_distance <= 0:
            raise ValueError('Orbital distance must be positive')

        if star_mass <= 0:
            raise ValueError('Star mass must be positive')

        return math.sqrt(orbital_distance ** 3 / star_mass)


    def calculate_equilibrium_temperature(self, star_luminosity: float, orbital_distance: float, albedo: float = 0.3,) -> float:
        if star_luminosity <= 0:
            raise ValueError('Star luminosity must be positive')

        if orbital_distance <= 0:
            raise ValueError('Orbital distance must be positive')

        if not 0 <= albedo <= 1:
            raise ValueError("Albedo must be between 0 and 1")

        return 278.5 * (star_luminosity *(1-albedo) / orbital_distance ** 2) ** 0.25


    def generate_planetary_system(self, star: Star) -> list[Planet]:
        planet_count = self.rng.randint(0, 10)
        planets = []

        for i in range(planet_count):
            planet = self.generate_planet(planet_id=1+1, name=f"{star.name}-{i + 1}", star=star)
            planets.append(planet)


        planets.sort(key=lambda planet: planet.orbital_distance)

        for i, planet in enumerate(planets, start=1):
            planet.id = i
            planet.name = f"{star.name}-{i}"

        return planets