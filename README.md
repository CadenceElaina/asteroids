# Asteroids

An Asteroids-style game in pygame, built through the Boot.dev course.

Run it with `uv run main.py`. W and S (or Up and Down) move the ship forward and back, A and D (or Left and Right) turn it, and Space shoots. After a game over, Enter replays and Q quits.

## Files

```
main.py                 entry point: window, sprite groups, game loop, HUD, game over panel
game/
├── constants.py        screen size, speeds, radii, spawn rate, shot settings, score rates, colors
├── logger.py           course-provided; writes game_state.jsonl and game_events.jsonl (gitignored)
└── sprites/            everything that lives in the sprite groups
    ├── circleshape.py  CircleShape, the base class every game object inherits from
    ├── player.py       Player: the triangle ship, turning, moving, shooting with a cooldown
    ├── shot.py         Shot: a small circle fired by the player
    ├── asteroid.py     Asteroid: a circle moving in a straight line that splits when shot
    └── asteroidfield.py  AsteroidField: spawns asteroids at the screen edges (course-provided)
notes/                  study notes and diagrams (images/ holds the diagrams)
```

| file | link |
|---|---|
| entry point | [main.py](main.py) |
| settings | [game/constants.py](game/constants.py) |
| logging | [game/logger.py](game/logger.py) |
| sprites | [circleshape.py](game/sprites/circleshape.py), [player.py](game/sprites/player.py), [shot.py](game/sprites/shot.py), [asteroid.py](game/sprites/asteroid.py), [asteroidfield.py](game/sprites/asteroidfield.py) |
| notes | [notes.txt](notes/notes.txt), [ideas.md](notes/ideas.md), [images/](notes/images/) |

`main.py` imports from the package (`from game.sprites.player import *`). Inside `game/sprites/`, modules import each other with relative imports: `.shot` means "same folder", `..constants` means "one folder up".

## How objects reach the game loop

```
Class.containers = (groups...)    set in main.py before any object exists
        │
Class(...)                        CircleShape.__init__ adds the new object to those groups
        │
updatable.update(dt)              every frame: player, asteroid field, asteroids, shots
drawable → d.draw(screen)         every frame: player, asteroids, shots
```
