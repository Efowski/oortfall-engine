import pytest

from oortfall.universe.star_generator import StarGenerator
from oortfall.universe.planet import Planet, PlanetType
from oortfall.universe.planet_generator import (
    PlanetGenerator,
    PLANETARY_MASS_RANGES,
)

@pytest.fixture
def test_star():
    generator = StarGenerator(seed=42017)

    return generator.generate_star_from_mass(
        star_id=1,
        name="Sol",
        mass=1.0,
    )


def test_generate_planet(test_star):
    generator = PlanetGenerator(seed=42017)

    planet = generator.generate_planet(
        planet_id=1,
        name="Oortfall-001",
        star=test_star,
    )

    assert isinstance(planet, Planet)
    assert planet.id == 1
    assert planet.name == "Oortfall-001"
    assert isinstance(planet.planet_type, PlanetType)


def test_generate_planet_with_type(test_star):
    generator = PlanetGenerator(seed=42017)

    planet = generator.generate_planet(
        planet_id=2,
        name="Oortfall-002",
        star=test_star,
        planet_type=PlanetType.ROCKY,
    )

    assert planet.planet_type == PlanetType.ROCKY


def test_planet_generator_deterministic():
    generator_a = PlanetGenerator(seed=42017)
    generator_b = PlanetGenerator(seed=42017)

    types_a = [
        generator_a.random_planet_type()
        for _ in range(20)
    ]

    types_b = [
        generator_b.random_planet_type()
        for _ in range(20)
    ]

    assert types_a == types_b


def test_planet_mass_ranges():
    generator = PlanetGenerator(seed=42017)

    for planet_type in PlanetType:
        min_mass, max_mass = PLANETARY_MASS_RANGES[planet_type]

        for _ in range(100):
            mass = generator.random_mass(planet_type)

            assert min_mass <= mass <= max_mass


def test_calculate_planet_radius():
    generator = PlanetGenerator(seed=42017)

    earth_radius = generator.calculate_radius(
        1.0, PlanetType.ROCKY
    )

    jupiter_radius = generator.calculate_radius(
        317.83, PlanetType.GAS_GIANT
    )

    assert earth_radius == 1.0
    assert abs(jupiter_radius - 11.2) < 0.01


def test_generated_planet_physical_properties(test_star):
    generator = PlanetGenerator(seed=42017)

    for planet_type in PlanetType:
        planet = generator.generate_planet(
            planet_id=1,
            name="Test Planet",
            star=test_star,
            planet_type=planet_type,
        )

        assert planet.mass > 0
        assert planet.radius > 0
        assert planet.orbital_distance > 0
        assert planet.orbital_period > 0
        assert planet.equilibrium_temperature > 0

        assert planet.radius == generator.calculate_radius(
            planet.mass, planet_type
        )

    
def test_generate_planetary_system(test_star):
    generator = PlanetGenerator(seed=42017)

    planets = generator.generate_planetary_system(test_star)

    assert isinstance(planets, list)
    assert 0 <= len(planets) <= 10

    distances = [
        planet.orbital_distance
        for planet in planets
    ]

    assert distances == sorted(distances)

    for i, planet in enumerate(planets, start=1):
        assert isinstance(planet, Planet)
        assert planet.id == i
        assert planet.name == f"{test_star.name}-{i}"
