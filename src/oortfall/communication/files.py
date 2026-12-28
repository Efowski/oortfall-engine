from oortfall.config import ORDERS_FILE, GAME_STATE_FILE
from oortfall.core.game_state import GameState
from oortfall.units.orders import load_travel_order
from oortfall.units.travel import execute_travel_order


def process_orders(game_state: GameState) -> None:
    if not ORDERS_FILE.exists():
        return

    try:
        order = load_travel_order(ORDERS_FILE)
        execute_travel_order(game_state, order)

        print(f"Order accepted: {order}")

    except (ValueError, KeyError, TypeError) as error:
        print(f"Order rejected: {error}")

    ORDERS_FILE.unlink()


def export_game_state(game_state: GameState) -> None:

    temp_file = GAME_STATE_FILE.with_suffix(".tmp")

    game_state.save_to_json(temp_file)

    temp_file.replace(GAME_STATE_FILE)