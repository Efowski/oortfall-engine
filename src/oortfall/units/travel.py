import math

from oortfall.core.game_state import GameState
from oortfall.units.orders import TravelOrder
from oortfall.units.ship import ShipStatus


def validate_travel_order(
    game_state: GameState,
    order: TravelOrder,
) -> None:

    ship = next(
        (ship for ship in game_state.ships
         if ship.id == order.ship_id),
        None,
    )

    if ship is None:
        raise ValueError("Ship not found")

    if ship.status != ShipStatus.IDLE:
        raise ValueError("Ship is not idle")

    origin = next(
        (system for system in game_state.galaxy.systems
         if system.id == ship.system_id),
        None,
    )

    if origin is None:
        raise ValueError("Origin system not found")

    target = next(
        (system for system in game_state.galaxy.systems
         if system.id == order.target_system_id),
        None,
    )

    if target is None:
        raise ValueError("Target system not found")

    if origin.id == target.id:
        raise ValueError("Ship is already in target system")

    distance = origin.distance_to(target)

    if distance > ship.travel_range:
        raise ValueError("Target system is out of range")


def execute_travel_order(game_state: GameState, order: TravelOrder) -> None:
    validate_travel_order(game_state, order)

    ship = next(
        ship for ship in game_state.ships
        if ship.id == order.ship_id
        )

    origin = next(
        system for system in game_state.galaxy.systems
        if system.id == ship.system_id
    )

    target = next(
        system for system in game_state.galaxy.systems
        if system.id == order.target_system_id
    )

    if not math.isfinite(ship.speed) or ship.speed <= 0:
        raise ValueError("Invalid ship speed")

    distance = origin.distance_to(target)
    travel_time = distance / ship.speed

    ship.status = ShipStatus.TRAVELING
    ship.target_system_id = target.id
    ship.travel_time_total = travel_time
    ship.travel_time_remaining = travel_time


def update_travel(game_state: GameState, delta_time: float) -> None:
    if not math.isfinite(delta_time) or delta_time < 0:
        raise ValueError("Invalid delta time")

    for ship in game_state.ships:

        if ship.status != ShipStatus.TRAVELING:
            continue

        ship.travel_time_remaining = max(
            0.0,
            ship.travel_time_remaining - delta_time,
        )

        if ship.travel_time_remaining == 0.0:

            ship.system_id = ship.target_system_id
            ship.target_system_id = None
            ship.status = ShipStatus.IDLE
            ship.travel_time_total = 0.0
