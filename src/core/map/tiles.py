
from src.core.settings import BLACK, BLUE, BROWN, GREEN, RED, WHITE

Colour = tuple[int, int, int]

# Long grass slower
# Some sort of sharp or poison effect
# Paths faster



class Tile:
    "Defines the base tile on the map. No effects or interactions."

    is_passable: bool = True
    speed_modifier: float = 1.0
    colour: Colour = WHITE
    texture: str | None = None

    @property
    def has_action(self):
        return hasattr(self, "action") and callable(self.action)


class GrassTile(Tile):
    "Grass textured tile with speed modifier."

    speed_modifier: float = 0.8
    colour: Colour = GREEN
    texture: str | None = "tiles/highland.png"


class WaterTile(Tile):
    "Water textured tile with speed modifier."

    speed_modifier: float = 1.2
    colour: Colour = BLUE
    texture: str | None = "tiles/water.png"


class GroundTile(Tile):
    "Ground textured tile with speed modifier."

    colour: Colour = BROWN
    texture: str | None = "tiles/path.png"


class ActionTile(Tile):
    "Adds red colour and triggers an event when stepped on."

    colour: Colour = RED

    def action(self):
        print("Action triggered! This could be a battle, item pickup, etc.")


class SolidTile(Tile):
    "Solid Tile which is not passable"

    is_passable: bool = False
    colour: Colour = BLACK


TILE_REGISTRY = {
    0: Tile(),
    1: GrassTile(),
    2: WaterTile(),
    3: ActionTile(),
    4: SolidTile(),
    5: GroundTile(),
}
