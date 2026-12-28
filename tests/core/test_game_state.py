from oortfall.universe.galaxy import Galaxy
from oortfall.core.game_state import GameState
from oortfall.core.game import create_new_game

import json


def test_create_game_state():
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(100)

    starting_system = galaxy.select_starting_system()

    game_state = GameState(
        galaxy=galaxy,
        starting_system_id=starting_system.id,
    )

    assert game_state.galaxy is galaxy
    assert game_state.starting_system_id == starting_system.id



def test_game_state_json_export(tmp_path):
    galaxy = Galaxy(name="Oortfall Sector", seed=42017)
    galaxy.generate_systems(100)

    starting_system = galaxy.select_starting_system()

    game_state = GameState(
        galaxy=galaxy,
        starting_system_id=starting_system.id,
    )

    file_path = tmp_path / "game_state.json"
    game_state.save_to_json(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data["galaxy_name"] == galaxy.name
    assert data["galaxy_seed"] == galaxy.seed
    assert data["starting_system_id"] == starting_system.id



def test_ship_json_export(tmp_path):
    game_state = create_new_game(seed=42017)

    file_path = tmp_path / "game_state.json"
    game_state.save_to_json(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data["ships"]) == 1

    scout = game_state.ships[0]
    exported_ship = data["ships"][0]

    assert exported_ship["id"] == scout.id
    assert exported_ship["name"] == scout.name
    assert exported_ship["ship_type"] == scout.ship_type.value
    assert exported_ship["system_id"] == scout.system_id
    assert exported_ship["speed"] == scout.speed
    assert exported_ship["travel_range"] == scout.travel_range

