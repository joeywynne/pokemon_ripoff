import pygame

from src.behaviours.interactions import process_interaction
from src.core.game_state import GameState
from src.core.map.collision_map import CollisionMap
from src.entities.entity import Entity
from src.entities.player import Player
from src.utils import normalise_vector


def move_entities(
    entities: list[Entity],
    collision_map: CollisionMap,
    game_state: GameState,
    player: Player,
) -> None:
    """Move all entities based on their desired moves and resolve collisions.

    Returns a list of entities that have been captured
    """
    # Each entity now has a desired velocity.
    # Use this to try and move them and then resolve any issues with collisions.
    previous_positions = {entity.id: (entity.x, entity.y) for entity in entities}

    # First move the entities preventing movement into non-accessible tiles
    for entity in entities:
        move_entity(entity, collision_map)

    # Attempt to resolve all collisions between entities
    resolve_all_collisions(entities, collision_map, game_state, player)

    # Remove any entities that are no longer active (e.g., caught, destroyed)
    entities[:] = [entity for entity in entities if entity.is_active]

    # Final safety check to ensure no entity is stuck
    for entity in entities:
        previous_position = previous_positions.get(entity.id)
        final_safety(entity, collision_map, previous_position)


def move_entity(entity, collision_map: CollisionMap):
    """Move an entity based on its desired velocity

    This function checks for collisions with the collision map and adjusts the entity's position accordingly.
    """
    dx, dy = entity.desired_velocity
    actual_dx = 0
    actual_dy = 0

    if dx != 0:
        target_rect = entity.get_rect().move(dx, 0)
        if can_move_to(target_rect, collision_map):
            entity.x += dx
            actual_dx = dx

    if dy != 0:
        target_rect = entity.get_rect().move(0, dy)
        if can_move_to(target_rect, collision_map):
            entity.y += dy
            actual_dy = dy

    entity.desired_velocity = [actual_dx, actual_dy]

    if entity.desired_velocity != [0.0, 0.0]:
        entity.facing = normalise_vector(entity.desired_velocity)


def final_safety(
    entity,
    collision_map: CollisionMap,
    previous_position: tuple[float, float] | None = None,
):
    """Ensure the entity is not stuck in a wall after movement."""
    if can_move_to(entity.get_rect(), collision_map):
        return

    # Try previous position
    prev_x, prev_y = previous_position
    entity.x = prev_x
    entity.y = prev_y
    if not can_move_to(entity.get_rect(), collision_map):
        # We are in trouble - previous position is also blocked
        entity.x = round(entity.x)
        entity.y = round(entity.y)
        entity.desired_velocity = [0.0, 0.0]

    entity.velocity = entity.desired_velocity


def can_move_to(target_rect: pygame.Rect, collision_map: CollisionMap) -> bool:
    return not collision_map.collides(target_rect)


def resolve_all_collisions(
    entities: list[Entity],
    collision_map: CollisionMap,
    game_state: GameState,
    player: Player,
):
    """Resolve any collisions between entities.

    Resolve collisions after we have attempted to move our entities.
    This is done in multiple passes to ensure that all collisions are resolved.

    Order:
      1. Identify collisions
      2. Resolve interactions (e.g., catching a Pokemon)
      3. Resolve other entity vs entity collisions (movement blocking)
    """

    for _ in range(5):  # Multiple passes to resolve entity collisions
        any_collisions_resolved = False

        # Check each pair of entities for collision
        for i in range(len(entities)):
            for j in range(i + 1, len(entities)):
                a = entities[i]
                b = entities[j]

                if entities_collide(a, b) and abs(a.z - b.z) < 3.0:
                    if not all((a.is_active, b.is_active)):
                        continue

                    process_interaction(a, b, player, game_state)

                    push_entities_apart(a, b, collision_map)
                    any_collisions_resolved = True

        # No more collisions, we can stop early
        if not any_collisions_resolved:
            break


def push_entities_apart(a: Entity, b: Entity, collision_map: CollisionMap):
    """Use momentum to push two colliding entities apart."""
    # Calculate the direction from a to b
    dx = b.x - a.x
    dy = b.y - a.y
    dist = (dx**2 + dy**2) ** 0.5 + 0.001  # Avoid division by zero

    # Normal vector
    nx = dx / dist
    ny = dy / dist

    # Overlap
    overlap = (a.size + b.size) / 2 - dist + 1.0  # Give a small buffer
    if overlap <= 0:
        return

    total_mass = a.mass + b.mass
    a_push = b.mass / total_mass
    b_push = a.mass / total_mass
    push_distance = overlap * 0.65

    # Apply the push
    a_target_x = a.x - nx * push_distance * a_push
    a_target_y = a.y - ny * push_distance * a_push
    b_target_x = b.x + nx * push_distance * b_push
    b_target_y = b.y + ny * push_distance * b_push

    a_target = a.get_rect().move(a_target_x - a.x, a_target_y - a.y)
    a_can_move = can_move_to(a_target, collision_map)
    b_target = b.get_rect().move(b_target_x - b.x, b_target_y - b.y)
    b_can_move = can_move_to(b_target, collision_map)

    if a_can_move and b_can_move:
        a.x = a_target_x
        a.y = a_target_y
        b.x = b_target_x
        b.y = b_target_y
        return

    if a_can_move:
        # b is blocked by wall/map edge, so a takes more of the separation.
        a_new_x = a.x - nx * push_distance
        a_new_y = a.y - ny * push_distance

        target = a.get_rect().move(a_new_x - a.x, a_new_y - a.y)
        if can_move_to(target, collision_map):
            a.x = a_new_x
            a.y = a_new_y
        return

    if b_can_move:
        # a is blocked by wall/map edge, so b takes more of the separation.
        b_new_x = b.x + nx * push_distance
        b_new_y = b.y + ny * push_distance

        target = b.get_rect().move(b_new_x - b.x, b_new_y - b.y)
        if can_move_to(target, collision_map):
            b.x = b_new_x
            b.y = b_new_y
        return


def entities_collide(a: Entity, b: Entity) -> bool:
    """Check if two entities are overlapping"""
    return a.get_rect().colliderect(b.get_rect())
