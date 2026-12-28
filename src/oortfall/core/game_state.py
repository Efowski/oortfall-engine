import json
from dataclasses import dataclass, field

from oortfall.universe.galaxy import Galaxy
from oortfall.units.ship import Ship

@dataclass
class GameState:
    galaxy: Galaxy
    starting_system_id: int
    ships: list[Ship] = field(default_factory=list)


    def to_dict(self) -> dict:
        return {
            'galaxy_name': self.galaxy.name,
            'galaxy_seed': self.galaxy.seed,
            'starting_system_id': self.starting_system_id,
            'ships': [
                {
                    'id': ship.id,
                    'name': ship.name,
                    'ship_type': ship.ship_type.value, 
                    'system_id': ship.system_id,
                    'speed': ship.speed, 
                    'travel_range': ship.travel_range, 
                    "status": ship.status.value,
                    "target_system_id": ship.target_system_id,
                    "travel_time_total": ship.travel_time_total,
                    "travel_time_remaining": ship.travel_time_remaining,
                }
                for ship in self.ships

            ]
        }


    def save_to_json(self, filename: str) -> None:
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(self.to_dict(), file, indent=4)
