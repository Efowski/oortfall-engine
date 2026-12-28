from oortfall.universe.galaxy import StarSystem
from oortfall.universe.star import Star, SpectralType


def test_star_system_can_have_multiple_stars():
    system = StarSystem(1, 'Alpha Centuari', 10.0, 20.0)

    star_a = Star(1, 'Star A', SpectralType.A)
    star_b = Star(2, 'Star B', SpectralType.B)

    system.stars.append(star_a)
    system.stars.append(star_b)

    assert len(system.stars) == 2
    assert system.stars[0].name == 'Star A'
    assert system.stars[1].name == 'Star B'
    