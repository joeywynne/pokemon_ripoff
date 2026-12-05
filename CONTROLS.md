# Player Controls

Keep this file in sync with the Pygame key handling in `src/`.

## Movement

| Key | Action |
| --- | --- |
| Arrow Left | Move left |
| Arrow Right | Move right |
| Arrow Up | Move up |
| Arrow Down | Move down |

Holding opposite or perpendicular arrow keys can combine movement directions.

## Pokeballs

| Key | Action |
| --- | --- |
| Hold Space | Charge a Pokeball throw |
| Release Space | Throw the Pokeball toward the current targeted Pokemon or the player's facing direction |

The target indicator and trajectory preview show the throw target and charge direction while aiming.

## Party

| Key | Action |
| --- | --- |
| P | Open the party screen |
| Up / Down | Navigate party entries while the party screen is open |
| Space | Select or deselect the highlighted Pokemon as the buddy |
| R | Rename the highlighted Pokemon |
| Enter | Close the party screen |
| Escape | Close the party screen or cancel a rename |

## Buddy

| Key | Action |
| --- | --- |
| A | Toggle the player's current target as the buddy's attack target |

Press A again while the target is selected to clear it. When no attack target is selected, the buddy follows the player.

## Text Input

| Key | Action |
| --- | --- |
| A-Z, 0-9, and printable symbols | Enter text |
| Backspace | Remove the previous character |
| Enter | Submit text |
| Escape | Cancel text entry |

## Other

| Key | Action |
| --- | --- |
| I | Open the inventory screen |
| Close window | Quit the game |

The inventory action is currently a placeholder and does not open an implemented inventory screen.
