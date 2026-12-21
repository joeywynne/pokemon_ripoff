from src.behaviours.composite_behaviours import BuddyBehaviour
from src.behaviours.movement_system import move_entities
from src.contracts import UpdateContext
from src.core.game_state import GameState
from src.core.map.collision_map import CollisionMap
from src.core.map.tile_map import TileMap
from src.core.settings import SCREEN_HEIGHT, SCREEN_WIDTH
from src.entities.player import Player
from src.entities.pokemon import generate_pokemon


class World:
    def __init__(
        self, game_state: GameState, tile_map: TileMap, collision_map: CollisionMap
    ):
        self.map_width = tile_map.width * tile_map.grid_size
        self.map_height = tile_map.height * tile_map.grid_size
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.pokemon = generate_pokemon(6, self.map_width, self.map_height)
        self.active_entities = self.pokemon + [self.player]
        self.collision_map = collision_map
        self.game_state = game_state

    def update(self, keys):
        # Get the desired moves for all entities
        new_entities = []
        for entity in self.active_entities:
            context = UpdateContext(
                keys=keys,
                nearby_entities=self.active_entities,
                player_position=self.player,
                map_size=(self.map_width, self.map_height),
            )
            pokeball = entity.update_intended(context)
            if pokeball:
                new_entities.append(pokeball)

        # Add the pokeball to the entities list if it was created
        if new_entities != []:
            self.active_entities.extend(new_entities)

        move_entities(
            self.active_entities, self.collision_map, self.game_state, self.player
        )

    def swap_buddy(self, buddy_index):
        player_x = self.player.x + self.player.size / 2
        player_y = self.player.y + self.player.size / 2

        buddy = self.game_state.swap_buddy(buddy_index, player_x, player_y)
        self.active_entities[:] = [
            entity for entity in self.active_entities if entity.is_active
        ]
        if buddy:
            self.active_entities.append(buddy)

    def toggle_buddy_attack_target(self):
        buddy = self.game_state.get_buddy()
        target = self.player.current_target
        if buddy and target:
            controller = buddy.movement_controller
            if isinstance(controller, BuddyBehaviour):
                controller.toggle_attack_target(target)
