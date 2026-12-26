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
