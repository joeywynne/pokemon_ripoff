import os

import pytest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


@pytest.fixture
def tile_map():
    from src.core.map.tile_map import TileMap

    return TileMap(20, 20)


@pytest.fixture
def collision_map(tile_map):
    from src.core.map.collision_map import generate_collision_map

    return generate_collision_map(tile_map)


@pytest.fixture
def game_state():
    from src.core.game_state import GameState

    return GameState.new_game()


@pytest.fixture
def world(game_state, tile_map, collision_map):
    from src.core.world import World

    return World(game_state, tile_map, collision_map)


@pytest.fixture
def game(tile_map, collision_map):
    import pygame

    from src.core.game import Game

    instance = Game(tile_map, collision_map)
    try:
        yield instance
    finally:
        pygame.quit()
