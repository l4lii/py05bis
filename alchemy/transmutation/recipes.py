from elements import create_fire as create_fire
from ..elements import create_air as create_air
from ..potions import strength_potion as strength_potion


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to Gold: brew"
            f" '{create_air()}' and "
            f"'{strength_potion()}' "
            f"mixed with '{create_fire()}'")
