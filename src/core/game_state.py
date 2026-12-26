from dataclasses import dataclass, field
from uuid import UUID

from src.core.events import PokemonCapturedEvent
from src.entities.pokemon import Pokemon
from src.pokemon.registry import ALL_SPECIES


@dataclass
class GameState:
    party: list[Pokemon] = field(default_factory=list)
    pokedex: dict[str, bool] = field(default_factory=dict)
    buddy_id: UUID | None = None
    pending_events: list = field(default_factory=list)
    reputation: int = 0
    money: int = 0
    # items: list[Items] = field(default_factory=list)

    @classmethod
    def new_game(cls):
        return cls(pokedex={species.name: False for species in ALL_SPECIES})

    @property
    def party_size(self) -> int:
        return len(self.party)

    @property
    def captured_pokemon_count(self) -> int:
        return sum(1 for captured in self.pokedex.values() if captured)

    @property
    def remaining_pokemon_to_catch(self) -> int:
        return sum(1 for captured in self.pokedex.values() if not captured)

    def add_pokemon_to_party(self, pokemon: Pokemon) -> None:
        self.party.append(pokemon)
        self.pokedex[pokemon.species.name] = True
        self.pending_events.append(PokemonCapturedEvent(pokemon=pokemon))

    def remove_pokemon_from_party(self, pokemon: Pokemon) -> None:
        if pokemon.is_buddy:
            self.buddy_id = None
        pokemon.is_active = False
        self.party.remove(pokemon)

    def get_buddy(self) -> Pokemon | None:
        return try_get_pokemon(self.party, self.buddy_id)

    def select_buddy(self, buddy_id: UUID | None):
        if not ((buddy_id in [p.id for p in self.party]) or (buddy_id is None)):
            raise ValueError(
                f"Trying to select a buddy with id: {buddy_id}. This does not exist"
            )
        self.buddy_id = buddy_id


def try_get_pokemon(party: list[Pokemon], pokemon_id: UUID | None) -> Pokemon | None:
    for pokemon in party:
        if pokemon.id == pokemon_id:
            return pokemon
