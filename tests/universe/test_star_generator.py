from oortfall.universe.star_generator import StarGenerator, STELLAR_MASS_RANGES
from oortfall.universe.star import SpectralType
import pytest

def test_generate_star():
    generator = StarGenerator(seed=42701)
    star = generator.generate_star(star_id=1, name='Sol', spectral_type=SpectralType.G)

    assert star.id == 1
    assert star.name == 'Sol'
    assert star.spectral_type == SpectralType.G
    assert 0.80 <= star.mass <= 1.04
    assert star.luminosity is not None
    assert star.luminosity > 0
    assert star.radius is not None
    assert star.radius > 0
    assert star.temperature is not None
    assert star.temperature > 0


def test_spectral_type_generation_is_deterministic():
    generator_a = StarGenerator(seed=42701)
    generator_b = StarGenerator(seed=42701)

    types_a = [generator_a.random_spectral_type() for _ in range(100)]
    types_b = [generator_b.random_spectral_type() for _ in range(100)]

    assert types_a == types_b


def test_mass_within_random():
    generator = StarGenerator(seed=42701)

    for spectral_type in SpectralType:
        min_mass, max_mass = STELLAR_MASS_RANGES[spectral_type]

        for _ in range(100):
            mass = generator.random_mass(spectral_type)
            assert min_mass <= mass <= max_mass


def test_random_mass_is_deterministic():
    generator_a = StarGenerator(seed=42701)
    generator_b = StarGenerator(seed=42701)

    masses_a = [generator_a.random_mass(SpectralType.G)
                for _ in range(100)]
    masses_b = [generator_b.random_mass(SpectralType.G)
                for _ in range(100)]

    assert masses_a == masses_b


def test_calculate_radius():
    generator = StarGenerator(seed=42701)
    assert generator.calculate_radius(1.0) == 1.0
    assert generator.calculate_radius(0.5) > 0
    assert generator.calculate_radius(2.0) > 1.0


def test_calculate_luminosity():
    generator = StarGenerator(seed=42701)
    assert generator.calculate_luminosity(1.0) == 1.0
    assert generator.calculate_luminosity(0.5) < 1.0
    assert generator.calculate_luminosity(2.0) > 1.0


def test_calculate_temperature():
    generator = StarGenerator(seed=42701)

    temperature = generator.calculate_temperature(luminosity=1.0, radius=1.0)
    assert temperature == pytest.approx(5772.0)


def test_classify_spectral_type():
    generator = StarGenerator(seed=42017)

    assert generator.classify_spectral_type(3200) == SpectralType.M
    assert generator.classify_spectral_type(4500) == SpectralType.K
    assert generator.classify_spectral_type(5772) == SpectralType.G
    assert generator.classify_spectral_type(6500) == SpectralType.F
    assert generator.classify_spectral_type(8500) == SpectralType.A
    assert generator.classify_spectral_type(15000) == SpectralType.B
    assert generator.classify_spectral_type(35000) == SpectralType.O


def test_generate_star_from_mass():
    generator = StarGenerator(seed=42017)

    star = generator.generate_star_from_mass(
        star_id=1,
        name="Sol",
        mass=1.0,
    )

    assert star.id == 1
    assert star.name == "Sol"
    assert star.mass == 1.0
    assert star.radius == pytest.approx(1.0)
    assert star.luminosity == pytest.approx(1.0)
    assert star.temperature == pytest.approx(5772.0)
    assert star.spectral_type == SpectralType.G



def test_generate_star_with_requested_spectral_type():
    generator = StarGenerator(seed=42017)

    for spectral_type in SpectralType:
        for i in range(100):
            star = generator.generate_star(
                star_id=i + 1,
                name=f"Test-{spectral_type.value}-{i + 1}",
                spectral_type=spectral_type,
            )

            assert star.spectral_type == spectral_type
            assert star.mass > 0
            assert star.radius > 0
            assert star.luminosity > 0
            assert star.temperature > 0
