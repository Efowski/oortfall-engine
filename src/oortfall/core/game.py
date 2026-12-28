from oortfall.universe.galaxy import Galaxy
from oortfall.core.game_state import GameState
from oortfall.units.ship import create_scout


def create_new_game(seed: int, system_count: int = 100,) -> GameState:
    galaxy = Galaxy(name='Oortfall Sector', seed=seed)
    galaxy.generate_systems(system_count)

    starting_system = galaxy.select_starting_system()

    game_state = GameState(galaxy=galaxy, starting_system_id=starting_system.id)

    scout = create_scout(ship_id=4, system_id=starting_system.id)

    game_state.ships.append(scout)

    return game_state

