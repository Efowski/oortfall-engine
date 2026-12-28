
import time

from oortfall.core.game_state import GameState
from oortfall.communication.files import process_orders, export_game_state
from oortfall.units.travel import update_travel

from oortfall.config import ensure_data_dir


def run_simulation(game_state: GameState) -> None:
    ensure_data_dir()

    tick_interval = 1.0
    delta_time = 0.1

    print("Oortfall simulation started")

    try:
        while True:

            process_orders(game_state)

            update_travel(game_state, delta_time)
            export_game_state(game_state)

            for ship in game_state.ships:
                print(
                    f"{ship.name} | "
                    f"{ship.status.value} | "
                    f"System: {ship.system_id} | "
                    f"Remaining: {ship.travel_time_remaining:.2f}"
                )

            time.sleep(tick_interval)

    except KeyboardInterrupt:
        print("Simulation stopped")
