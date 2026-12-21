def test_source_package_imports():
    from src.core.game import Game
    from src.core.game_state import GameState

    assert Game is not None
    assert GameState is not None


def test_pygame_initializes_in_headless_test_environment():
    import pygame

    assert pygame.init()[0] > 0

    screen = pygame.display.set_mode((320, 240))
    pygame.display.set_caption("Pygame test smoke screen")
    clock = pygame.time.Clock()

    screen.fill((0, 0, 0))
    pygame.display.flip()
    clock.tick(60)

    assert pygame.display.get_surface() is screen

    pygame.display.quit()
    pygame.quit()


def test_application_help_entry_point(monkeypatch, capsys):
    import pytest

    from src.main import main

    monkeypatch.setattr("sys.argv", ["pokemon_ripoff", "--help"])

    with pytest.raises(SystemExit) as exit_info:
        main()

    assert exit_info.value.code == 0
    assert "Run the Pokemon Ripoff game." in capsys.readouterr().out


def test_buddy_attack_target_toggle_uses_controller():
    from src.behaviours.composite_behaviours import BuddyBehaviour
    from src.entities.entity import Entity, SpriteInfo

    controller = BuddyBehaviour()
    target = Entity(
        x=100,
        y=100,
        size=20,
        mass=1,
        speed=1,
        sprite_info=SpriteInfo(relative_path=""),
        movement_controller=controller,
    )

    controller.toggle_attack_target(target)
    assert controller.attack_target is target

    controller.toggle_attack_target(target)
    assert controller.attack_target is None


def test_game_routes_party_key_to_gameplay_input(monkeypatch):
    import pygame

    from src.core.game import Game
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap

    tile_map = TileMap(20, 20)
    game = Game(tile_map, generate_collision_map(tile_map))
    try:
        event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_p)
        monkeypatch.setattr(pygame.event, "get", lambda: [event])

        game.handle_events()

        assert game.ui_handler.is_open
    finally:
        pygame.quit()


def test_world_updates_abra_near_player():
    from src.core.game_state import GameState
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap
    from src.core.world import World
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    tile_map = TileMap(20, 20)
    world = World(GameState.new_game(), tile_map, generate_collision_map(tile_map))
    abra = Pokemon(100, 100, ABRA)
    world.player.x, world.player.y = 120, 100
    world.active_entities[:] = [abra]

    world.update({})

    assert abra.size < ABRA.size


def test_world_switches_and_removes_buddies():
    from src.core.game_state import GameState
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap
    from src.core.world import World
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    tile_map = TileMap(20, 20)
    state = GameState.new_game()
    first = Pokemon(0, 0, ABRA)
    second = Pokemon(0, 0, DROWZEE)
    first.is_active = second.is_active = False
    state.party.extend([first, second])
    world = World(state, tile_map, generate_collision_map(tile_map))
    entities = world.active_entities

    world.player.x = 100 - world.player.size / 2
    world.player.y = 120 - world.player.size / 2
    world.swap_buddy(0)
    assert state.get_buddy() is first
    assert first.is_active and first.is_buddy
    assert (first.x, first.y) == (100, 120)
    assert entities.count(first) == 1

    world.player.x = 200 - world.player.size / 2
    world.player.y = 220 - world.player.size / 2
    world.swap_buddy(0)
    assert entities.count(first) == 1
    assert (first.x, first.y) == (100, 120)

    world.swap_buddy(1)
    assert state.get_buddy() is second
    assert not first.is_active and not first.is_buddy
    assert first not in entities
    assert second.is_active and second.is_buddy
    assert (second.x, second.y) == (200, 220)
    assert entities.count(second) == 1

    world.swap_buddy(-1)
    assert state.get_buddy() is None
    assert not second.is_active and not second.is_buddy
    assert second not in entities
    assert world.player in entities
    assert world.active_entities is entities


def test_closing_party_screen_places_buddy_in_world():
    import pygame

    from src.core.game import Game
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    tile_map = TileMap(20, 20)
    game = Game(tile_map, generate_collision_map(tile_map))
    try:
        buddy = Pokemon(0, 0, ABRA)
        buddy.is_active = False
        game.game_state.party.append(buddy)
        entities = game.world.active_entities

        game.open_party_screen()
        game.ui_handler.handle_event(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        )
        game.ui_handler.handle_event(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
        )

        player = game.world.player
        assert not game.ui_handler.is_open
        assert game.game_state.get_buddy() is buddy
        assert (buddy.x, buddy.y) == (
            player.x + player.size / 2,
            player.y + player.size / 2,
        )
        assert buddy in entities
        assert game.renderer.entities_renderer.entities is entities
    finally:
        pygame.quit()


def test_world_toggles_buddy_attack_target():
    from src.core.game_state import GameState
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap
    from src.core.world import World
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    tile_map = TileMap(20, 20)
    state = GameState.new_game()
    buddy = Pokemon(0, 0, ABRA)
    state.party.append(buddy)
    world = World(state, tile_map, generate_collision_map(tile_map))
    world.swap_buddy(0)
    first_target = Pokemon(100, 100, ABRA)
    second_target = Pokemon(200, 200, DROWZEE)
    controller = buddy.movement_controller

    world.player.current_target = first_target
    world.toggle_buddy_attack_target()
    assert controller.attack_target is first_target

    world.toggle_buddy_attack_target()
    assert controller.attack_target is None

    world.toggle_buddy_attack_target()
    world.player.current_target = second_target
    world.toggle_buddy_attack_target()
    assert controller.attack_target is second_target

    world.player.current_target = None
    world.toggle_buddy_attack_target()
    assert controller.attack_target is second_target


def test_world_attack_target_without_buddy_or_buddy_controller():
    from src.behaviours.behaviour import StationaryBehaviour
    from src.core.game_state import GameState
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap
    from src.core.world import World
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    tile_map = TileMap(20, 20)
    state = GameState.new_game()
    world = World(state, tile_map, generate_collision_map(tile_map))
    world.player.current_target = Pokemon(100, 100, ABRA)

    world.toggle_buddy_attack_target()
    assert state.get_buddy() is None

    buddy = Pokemon(0, 0, ABRA)
    state.party.append(buddy)
    world.swap_buddy(0)
    controller = StationaryBehaviour()
    buddy.movement_controller = controller
    world.toggle_buddy_attack_target()
    assert buddy.movement_controller is controller


def test_game_routes_attack_key_to_world(monkeypatch):
    import pygame

    from src.core.game import Game
    from src.core.map.collision_map import generate_collision_map
    from src.core.map.tile_map import TileMap

    tile_map = TileMap(20, 20)
    game = Game(tile_map, generate_collision_map(tile_map))
    try:
        calls = []
        monkeypatch.setattr(
            game.world,
            "toggle_buddy_attack_target",
            lambda: calls.append(True),
            raising=False,
        )
        event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a)
        monkeypatch.setattr(pygame.event, "get", lambda: [event])

        game.handle_events()

        assert calls == [True]
    finally:
        pygame.quit()
