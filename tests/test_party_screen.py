import pytest


def test_game_routes_party_key_to_gameplay_input(game, monkeypatch):
    import pygame

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_p)
    monkeypatch.setattr(pygame.event, "get", lambda: [event])

    game.handle_events()

    assert game.ui_handler.is_open


def test_closing_party_screen_places_buddy_in_world(game):
    import pygame

    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    buddy = Pokemon(0, 0, ABRA)
    buddy.is_active = False
    game.game_state.party.append(buddy)
    entities = game.world.active_entities

    game.open_party_screen()
    game.ui_handler.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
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


@pytest.mark.parametrize("has_buddy", [False, True])
def test_party_screen_opens_on_selected_buddy_or_first_row(game, has_buddy):
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    first = Pokemon(0, 0, ABRA)
    second = Pokemon(0, 0, DROWZEE)
    game.game_state.party.extend([first, second])
    if has_buddy:
        game.world.swap_buddy(second.id)

    game.open_party_screen()
    screen = game.ui_handler.ui_stack[-1]

    assert screen.selected_index == (1 if has_buddy else 0)
    assert screen.buddy_id == (second.id if has_buddy else None)


def test_party_screen_switches_buddy_only_when_closed(game):
    import pygame

    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    first = Pokemon(0, 0, ABRA)
    second = Pokemon(0, 0, DROWZEE)
    game.game_state.party.extend([first, second])
    game.world.swap_buddy(first.id)
    game.open_party_screen()
    screen = game.ui_handler.ui_stack[-1]

    screen.update({pygame.K_UP: False, pygame.K_DOWN: True})
    game.ui_handler.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))

    assert screen.selected_index == 1
    assert screen.buddy_id == second.id
    assert game.game_state.get_buddy() is first
    assert first in game.world.active_entities
    assert second not in game.world.active_entities

    game.ui_handler.handle_event(
        pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    )

    assert not game.ui_handler.is_open
    assert game.game_state.get_buddy() is second
    assert first not in game.world.active_entities
    assert second in game.world.active_entities


def test_party_screen_deselects_buddy_only_when_closed(game):
    import pygame

    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    buddy = Pokemon(0, 0, ABRA)
    game.game_state.party.append(buddy)
    game.world.swap_buddy(buddy.id)
    game.open_party_screen()
    screen = game.ui_handler.ui_stack[-1]

    game.ui_handler.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))

    assert screen.buddy_id is None
    assert game.game_state.get_buddy() is buddy
    assert buddy in game.world.active_entities

    game.ui_handler.handle_event(
        pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    )

    assert not game.ui_handler.is_open
    assert game.game_state.get_buddy() is None
    assert buddy not in game.world.active_entities


def test_empty_party_screen_handles_input_and_closes(game):
    import pygame

    game.open_party_screen()
    screen = game.ui_handler.ui_stack[-1]

    screen.update({pygame.K_UP: False, pygame.K_DOWN: True})
    screen.update({pygame.K_UP: True, pygame.K_DOWN: False})
    game.ui_handler.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
    game.ui_handler.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_r))
    game.ui_handler.render(game.screen)

    assert screen.selected_index == 0
    assert screen.buddy_id is None
    assert game.ui_handler.ui_stack[-1] is screen

    game.ui_handler.handle_event(
        pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    )

    assert not game.ui_handler.is_open
    assert game.game_state.get_buddy() is None
