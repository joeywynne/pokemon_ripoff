from src.behaviours.behaviour import (
    FleeBehaviour,
    FollowBehaviour,
    PacingBehaviour,
    PlayerBehaviour,
    PokeballBehaviour,
    StationaryBehaviour,
    TeleportBehaviour,
)
from src.behaviours.composite_behaviours import (
    StationaryTeleportBehaviour,
    StationaryWanderBehaviour,
    WanderFleeBehaviour,
    WanderFollowBehaviour,
)

BEHAVIOUR_FACTORIES = {
    "player": PlayerBehaviour,
    "pokeball": PokeballBehaviour,
    "stationary": StationaryBehaviour,
    "pacing": PacingBehaviour,
    "follow": FollowBehaviour,
    "flee": FleeBehaviour,
    "teleport": TeleportBehaviour,
    "stationary_wander": StationaryWanderBehaviour,
    "stationary_teleport": StationaryTeleportBehaviour,
    "wander_follow": WanderFollowBehaviour,
    "wander_flee": WanderFleeBehaviour,
}
