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
