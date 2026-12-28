import random
from oortfall.universe.star import Star, SpectralType


STELLAR_MASS_RANGES = {
    SpectralType.M: (0.08, 0.45),
    SpectralType.K: (0.45, 0.80),
    SpectralType.G: (0.80, 1.04),
    SpectralType.F: (1.04, 1.40),
    SpectralType.A: (1.40, 2.10),
    SpectralType.B: (2.10, 16.00),
    SpectralType.O: (16.00, 100.00),
}

STELLAR_TEMPERATURE_RANGES = {
    SpectralType.M: (2400, 3700),
    SpectralType.K: (3700, 5200),
    SpectralType.G: (5200, 6000),
    SpectralType.F: (6000, 7500),
    SpectralType.A: (7500, 10000),
    SpectralType.B: (10000, 30000),
    SpectralType.O: (30000, float("inf")),
}


class StarGenerator:
    def __init__(self, seed: int):
        self.rng = random.Random(seed)


    
    
    def generate_star(
        self,
        star_id: int,
        name: str,
        spectral_type: SpectralType | None = None,
    ) -> Star:
        if spectral_type is None:
            spectral_type = self.random_spectral_type()

        for _ in range(1000):
            mass = self.random_mass(spectral_type)

            star = self.generate_star_from_mass(
                star_id=star_id,
                name=name,
                mass=mass,
            )

            if star.spectral_type == spectral_type:
                return star

        raise ValueError(
            f"Could not generate star of type {spectral_type.value}"
        )




    def random_spectral_type(self) -> SpectralType:
        spectral_types = [
            SpectralType.M,
            SpectralType.K,
            SpectralType.G,
            SpectralType.F,
            SpectralType.A,
            SpectralType.B,
            SpectralType.O,
        ]

        weights = [76, 12, 7.5, 3, 1, 0.49, 0.01]

        return self.rng.choices(spectral_types, weights=weights, k=1)[0]
    

    def random_mass(self, spectral_type: SpectralType) -> float:
        min_mass, max_mass = STELLAR_MASS_RANGES[spectral_type]
        return self.rng.uniform(min_mass, max_mass)


    def calculate_radius(self, mass: float) -> float:
        if mass < 1.0:
            return mass ** 0.8
        else:
            return mass ** 0.57


    def calculate_luminosity(self, mass: float) -> float:
        if mass < 0.43:
            return 0.23 * mass ** 2.3
        elif mass < 2.0:
            return mass ** 4
        elif mass < 20.0:
            return 1.5 * mass ** 3.5
        else:
            return 3200 * mass


    def calculate_temperature(self, luminosity: float, radius: float) -> float:
        return 5772 * (luminosity / radius**2) ** 0.25


    def is_temperature_valid(self, spectral_type: SpectralType, temperature: float) -> bool:
        min_temp, max_temp = STELLAR_TEMPERATURE_RANGES[spectral_type]
        return min_temp <= temperature <= max_temp

    
    def classify_spectral_type(
        self,
        temperature: float,
    ) -> SpectralType:
        if temperature >= 30000:
            return SpectralType.O
        elif temperature >= 10000:
            return SpectralType.B
        elif temperature >= 7500:
            return SpectralType.A
        elif temperature >= 6000:
            return SpectralType.F
        elif temperature >= 5200:
            return SpectralType.G
        elif temperature >= 3700:
            return SpectralType.K
        else:
            return SpectralType.M


    def generate_star_from_mass(self, star_id: int, name: str, mass: float) -> Star:
        if mass <= 0:
            raise ValueError("Star mass must be positive")

        radius = self.calculate_radius(mass)
        luminosity = self.calculate_luminosity(mass)
        temperature = self.calculate_temperature(luminosity, radius)
        spectral_type = self.classify_spectral_type(temperature)

        return Star(id=star_id, name=name, spectral_type=spectral_type, mass=mass, radius=radius, luminosity=luminosity, temperature=temperature)