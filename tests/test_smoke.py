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
