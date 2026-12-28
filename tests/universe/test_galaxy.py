from oortfall.universe.galaxy import Galaxy, StarSystem
from oortfall.universe.star import Star, SpectralType
from oortfall.universe.planet import Planet, PlanetType


import json


def test_distance_between_system():
     sol = StarSystem(1, 'Sol', 0.0, 0.0)
     alpha = StarSystem(2, 'Alpha', 3.0, 4.0)

     distance = sol.distance_to(alpha)
     assert distance == 5.0


def test_generate_systems_count():
     galaxy = Galaxy(name='Galaxy', seed=4209)
     galaxy.generate_systems(20)

     assert len(galaxy.systems) == 20

def test_generation_is_deterministic():
     galaxy_a = Galaxy(name='Galaxy A', seed=42231)
     galaxy_b = Galaxy(name='Galaxy B', seed=42231)

     galaxy_a.generate_systems(20)
     galaxy_b.generate_systems(20)

     assert galaxy_a.systems == galaxy_b.systems 

def test_find_nearest_systems():
     galaxy = Galaxy(name='Test Sector', seed=42231)

     sol = StarSystem(1, 'Sol', 0.0, 0.0)
     alpha = StarSystem(2, 'Alpha', 3.0, 4.0)
     beta = StarSystem(3, 'Beta', 10.0, 0.0)
     gamma = StarSystem(4, 'Gamma', 1.0, 1.0)

     galaxy.systems = [sol, alpha, beta, gamma]
     nearest = galaxy.find_nearest_systems(sol, count=3)
     assert [system.name for system in nearest] == [
        "Gamma",
        "Alpha",
        "Beta",
     ]


def test_create_star():
     sun = Star(1, 'Sun', SpectralType.G, 1.0, 1.0, 5772.0, 1.0, 4.6)
     assert sun.id == 1
     assert sun.name == "Sun"
     assert sun.spectral_type == SpectralType.G
     assert sun.mass == 1.0
     assert sun.temperature == 5772.0
     assert sun.catalog_id is None



def test_generated_systems_have_stars():
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)

    galaxy.generate_systems(100)

    assert len(galaxy.systems) == 100

    for system in galaxy.systems:
        assert isinstance(system, StarSystem)
        assert len(system.stars) == 1

        star = system.stars[0]

        assert isinstance(star, Star)
        assert star.mass > 0
        assert star.radius > 0
        assert star.luminosity > 0
        assert star.temperature > 0
        assert star.spectral_type is not None



def test_galaxy_json_export(tmp_path):
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(10)

    file_path = tmp_path / "galaxy.json"
    galaxy.save_to_json(str(file_path))

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data["name"] == "Oortfall Sector"
    assert data["seed"] == 42017
    assert len(data["systems"]) == 10

    for system in data["systems"]:
        assert len(system["stars"]) == 1
        assert isinstance(system["x"], float)
        assert isinstance(system["y"], float)
        assert isinstance(
            system["stars"][0]["spectral_type"], str
        )



def test_generated_systems_have_planets():
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(100)

    total_planets = 0

    for system in galaxy.systems:
        assert 0 <= len(system.planets) <= 10

        for planet in system.planets:
            assert isinstance(planet, Planet)
            assert planet.mass > 0
            assert planet.radius > 0
            assert planet.orbital_distance > 0
            assert planet.orbital_period > 0
            assert planet.equilibrium_temperature > 0

        total_planets += len(system.planets)

    assert total_planets > 0



def test_galaxy_planets_deterministic():
    galaxy_a = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy_b = Galaxy(name="Oortfall Sector", seed=42017)

    galaxy_a.generate_systems(100)
    galaxy_b.generate_systems(100)

    assert galaxy_a.systems == galaxy_b.systems



def test_galaxy_planets_json_export(tmp_path):
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(100)

    file_path = tmp_path / "galaxy.json"
    galaxy.save_to_json(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data["systems"]) == 100

    for system, exported_system in zip(
        galaxy.systems, data["systems"]
    ):
        assert "planets" in exported_system

        assert len(exported_system["planets"]) == len(
            system.planets
        )

        for planet, exported_planet in zip(
            system.planets, exported_system["planets"]
        ):
            assert exported_planet["id"] == planet.id
            assert exported_planet["name"] == planet.name
            assert exported_planet["planet_type"] == planet.planet_type.value
            assert exported_planet["mass"] == planet.mass
            assert exported_planet["radius"] == planet.radius
            assert exported_planet["orbital_distance"] == planet.orbital_distance
            assert exported_planet["orbital_period"] == planet.orbital_period
            assert exported_planet["equilibrium_temperature"] == planet.equilibrium_temperature


def test_find_starting_systems():
    galaxy = Galaxy(name='Test 1', seed=42701)
    galaxy.generate_systems(100)

    candidates = galaxy.find_starting_systems()

    assert len(candidates) > 0

    for system in candidates:
        assert any(
            star.spectral_type in (
                SpectralType.G,
                SpectralType.K,
            )
            for star in system.stars
        )

        assert any(
            planet.planet_type == PlanetType.ROCKY
            for planet in system.planets
        )


def test_select_starting_system():
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(100)

    starting_system = galaxy.select_starting_system()

    assert starting_system in galaxy.find_starting_systems()


def test_starting_system_deterministic():
    galaxy_a = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy_b = Galaxy(name="Oortfall Sector", seed=42017)

    galaxy_a.generate_systems(100)
    galaxy_b.generate_systems(100)

    assert (
        galaxy_a.select_starting_system().id
        == galaxy_b.select_starting_system().id
    )



def test_find_systems_in_range():
    galaxy = Galaxy(name="Test Galaxy", seed=42017)

    origin = StarSystem(id=1, name="Origin", x=0, y=0)
    nearby = StarSystem(id=2, name="Nearby", x=3, y=4)
    boundary = StarSystem(id=3, name="Boundary", x=15, y=0)
    distant = StarSystem(id=4, name="Distant", x=20, y=0)

    galaxy.systems = [origin, nearby, boundary, distant]

    result = galaxy.find_systems_in_range(
        origin,
        travel_range=15.0,
    )

    assert nearby in result
    assert boundary in result
    assert distant not in result
    assert origin not in result
    assert len(result) == 2



def test_no_systems_in_range():
    galaxy = Galaxy(name="Test Galaxy", seed=42017)

    origin = StarSystem(id=1, name="Origin", x=0, y=0)
    distant = StarSystem(id=2, name="Distant", x=30, y=0)

    galaxy.systems = [origin, distant]

    result = galaxy.find_systems_in_range(
        origin,
        travel_range=15.0,
    )

    assert result == []
