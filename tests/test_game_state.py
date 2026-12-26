def test_game_state_buddy_selection_does_not_change_world_properties():
    from src.behaviours.composite_behaviours import BuddyBehaviour
    from src.core.game_state import GameState
    from src.entities.pokemon import Pokemon
    from src.pokemon.species import ABRA, DROWZEE

    first = Pokemon(100, 120, ABRA)
    first.is_buddy = True
    first.movement_controller = BuddyBehaviour()
    second = Pokemon(200, 220, DROWZEE)
    second.is_active = False
    second.is_captured = True
    state = GameState(party=[first, second], buddy_id=first.id)
    world_properties = [
        (p.x, p.y, p.is_active, p.is_buddy, p.is_captured, p.movement_controller)
        for p in state.party
    ]

    state.select_buddy(second.id)

    assert state.get_buddy() is second
    assert [
        (p.x, p.y, p.is_active, p.is_buddy, p.is_captured, p.movement_controller)
        for p in state.party
    ] == world_properties

    state.select_buddy(None)
    assert state.get_buddy() is None
    assert [
        (p.x, p.y, p.is_active, p.is_buddy, p.is_captured, p.movement_controller)
        for p in state.party
    ] == world_properties
