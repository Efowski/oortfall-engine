from dataclasses import dataclass
from enum import Enum


class ShipType(Enum):
    SCOUT = 'scout'

class ShipStatus(Enum):
    IDLE = 'idle'
    TRAVELING = 'traveling'




@dataclass
class Ship:
    id: int
    name: str
    ship_type: ShipType
    system_id: int
    speed: float
    travel_range: float
    status: ShipStatus = ShipStatus.IDLE
    target_system_id: int | None = None
    travel_time_total: float = 0.0
    travel_time_remaining: float = 0.0



def create_scout(ship_id: int, system_id: int) -> Ship:
    return Ship(id=ship_id,
                 name=f"Scout-{ship_id:03d}",
                   ship_type=ShipType.SCOUT,
                     system_id=system_id, speed=1.0,
                       travel_range=15.0)


