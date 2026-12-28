from oortfall.universe.planet import PlanetType, Planet
from oortfall.universe.planet_generator import PlanetGenerator


def test_planet_create():
    earth = Planet(
        id = 1, 
        name='Earth',
        planet_type=PlanetType.ROCKY, 
        mass = 1.0,
        radius= 1.0,
        orbital_distance= 1.0,
        orbital_period= 1.0,
        equilibrium_temperature= 255.0,
    )

    assert earth.id == 1
    assert earth.name == "Earth"
    assert earth.planet_type == PlanetType.ROCKY
    assert earth.mass == 1.0
    assert earth.radius == 1.0
    assert earth.orbital_distance == 1.0
    assert earth.orbital_period == 1.0
    assert earth.equilibrium_temperature == 255.0

