import pytest

from oortfall.core.game import create_new_game
from oortfall.units.orders import TravelOrder
from oortfall.units.ship import ShipStatus
from oortfall.units.travel import (
    validate_travel_order,
    execute_travel_order,
    update_travel,
)


def test_valid_travel_order():
    game_state = create_new_game(seed=42017)
    scout = game_state.ships[0]

    order = TravelOrder(
        ship_id=scout.id,
        target_system_id=34,
    )

    validate_travel_order(game_state, order)

    assert scout.status == ShipStatus.IDLE
    assert scout.target_system_id is None


def test_travel_order_out_of_range():
    game_state = create_new_game(seed=42017)
    scout = game_state.ships[0]

    order = TravelOrder(
        ship_id=scout.id,
        target_system_id=94,
    )

    with pytest.raises(
        ValueError,
        match="Target system is out of range",
    ):
        execute_travel_order(game_state, order)

    assert scout.status == ShipStatus.IDLE
    assert scout.target_system_id is None


def test_execute_travel_order():
    game_state = create_new_game(seed=42017)
    scout = game_state.ships[0]

    order = TravelOrder(
        ship_id=scout.id,
        target_system_id=34,
    )

    execute_travel_order(game_state, order)

    assert scout.status == ShipStatus.TRAVELING
    assert scout.system_id == 3
    assert scout.target_system_id == 34
    assert scout.travel_time_total > 0
    assert scout.travel_time_remaining == scout.travel_time_total


def test_update_travel():
    game_state = create_new_game(seed=42017)
    scout = game_state.ships[0]

    order = TravelOrder(
        ship_id=scout.id,
        target_system_id=34,
    )

    execute_travel_order(game_state, order)

    initial_time = scout.travel_time_remaining

    update_travel(game_state, delta_time=0.5)

    assert scout.status == ShipStatus.TRAVELING
    assert scout.system_id == 3
    assert scout.travel_time_remaining == pytest.approx(
        initial_time - 0.5
    )


def test_travel_completion():
    game_state = create_new_game(seed=42017)
    scout = game_state.ships[0]

    order = TravelOrder(
        ship_id=scout.id,
        target_system_id=34,
    )

    execute_travel_order(game_state, order)

    update_travel(
        game_state,
        delta_time=scout.travel_time_total + 1.0,
    )

    assert scout.status == ShipStatus.IDLE
    assert scout.system_id == 34
    assert scout.target_system_id is None
    assert scout.travel_time_remaining == 0.0
    assert scout.travel_time_total == 0.0