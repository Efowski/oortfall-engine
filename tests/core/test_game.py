from oortfall.core.game import create_new_game
from oortfall.core.game_state import GameState
from oortfall.units.ship import ShipType


def test_create_new_game():
    game_state = create_new_game(seed=42701)

    assert isinstance(game_state, GameState)
    assert len(game_state.galaxy.systems) == 100
    assert len(game_state.ships) == 1

    scout = game_state.ships[0]
    assert scout.ship_type == ShipType.SCOUT
    assert scout.system_id == game_state.starting_system_id

    assert any(
        system.id == scout.system_id
        for system in game_state.galaxy.systems
    )