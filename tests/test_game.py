def test_game_routes_attack_key_to_world(game, monkeypatch):
    import pygame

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
