import json
from dataclasses import dataclass


@dataclass
class TravelOrder:
    ship_id: int
    target_system_id: int


    @classmethod
    def from_dict(cls, data: dict) -> 'TravelOrder':
        return cls(ship_id=data['ship_id'], target_system_id=data['target_system_id'])


def load_travel_order(filename: str) -> TravelOrder:

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    return TravelOrder.from_dict(data)
