from oortfall.units.ship import Ship, ShipType, create_scout


def test_create_scout():
    scout = create_scout(ship_id=1, system_id=3)


    assert isinstance(scout, Ship)
    assert scout.id == 1
    assert scout.name == "Scout-001"
    assert scout.ship_type == ShipType.SCOUT
    assert scout.system_id == 3
    assert scout.speed > 0
    assert scout.travel_range > 0