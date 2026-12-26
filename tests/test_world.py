def test_world_updates_abra_near_player(world):
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    abra = Pokemon(100, 100, ABRA)
    world.player.x, world.player.y = 120, 100
    world.active_entities[:] = [abra]

    world.update({})

    assert abra.size < ABRA.size


def test_world_switches_and_removes_buddies(world, game_state):
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    first = Pokemon(0, 0, ABRA)
    second = Pokemon(0, 0, DROWZEE)
    first.is_active = second.is_active = False
    game_state.party.extend([first, second])
    entities = world.active_entities

    world.player.x = 100 - world.player.size / 2
    world.player.y = 120 - world.player.size / 2
    world.swap_buddy(first.id)
    assert game_state.get_buddy() is first
    assert first.is_active and first.is_buddy
    assert (first.x, first.y) == (100, 120)
    assert entities.count(first) == 1

    world.player.x = 200 - world.player.size / 2
    world.player.y = 220 - world.player.size / 2
    world.swap_buddy(first.id)
    assert entities.count(first) == 1
    assert (first.x, first.y) == (100, 120)

    world.swap_buddy(second.id)
    assert game_state.get_buddy() is second
    assert not first.is_active and not first.is_buddy
    assert first not in entities
    assert second.is_active and second.is_buddy
    assert (second.x, second.y) == (200, 220)
    assert entities.count(second) == 1

    world.swap_buddy(None)
    assert game_state.get_buddy() is None
    assert not second.is_active and not second.is_buddy
    assert second not in entities
    assert world.player in entities
    assert world.active_entities is entities


def test_world_toggles_buddy_attack_target(world, game_state):
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    buddy = Pokemon(0, 0, ABRA)
    game_state.party.append(buddy)
    world.swap_buddy(buddy.id)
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


def test_world_attack_target_without_buddy_or_buddy_controller(world, game_state):
    from src.behaviours.behaviour import StationaryBehaviour
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA

    world.player.current_target = Pokemon(100, 100, ABRA)

    world.toggle_buddy_attack_target()
    assert game_state.get_buddy() is None

    buddy = Pokemon(0, 0, ABRA)
    game_state.party.append(buddy)
    world.swap_buddy(buddy.id)
    controller = StationaryBehaviour()
    buddy.movement_controller = controller
    world.toggle_buddy_attack_target()
    assert buddy.movement_controller is controller
