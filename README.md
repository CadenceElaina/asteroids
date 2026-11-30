# Asteroids

An Asteroids-style game in pygame, built through the Boot.dev course.

Run it with `uv run main.py`. W and S (or Up and Down) move the ship forward and back, A and D (or Left and Right) turn it, and Space shoots. After a game over, Enter replays and Q quits.

## Files

| file | what it holds |
|---|---|
| [main.py](main.py) | sets up the window and sprite groups, runs the game loop, draws the HUD and game over panel |
| [constants.py](constants.py) | screen size, speeds, radii, spawn rate, shot settings, score rates, colors |
| [circleshape.py](circleshape.py) | `CircleShape`, the base class every game object inherits from |
| [player.py](player.py) | `Player`: the triangle ship, turning, moving, and shooting with a cooldown |
| [shot.py](shot.py) | `Shot`: a small circle fired by the player |
| [asteroid.py](asteroid.py) | `Asteroid`: a circle moving in a straight line that splits when shot |
| [asteroidfield.py](asteroidfield.py) | `AsteroidField`: spawns asteroids at the screen edges (course-provided) |
| [logger.py](logger.py) | course-provided; writes `game_state.jsonl` for the Boot.dev tests (that log is gitignored) |
| [notes/](notes/) | study notes ([notes.txt](notes/notes.txt), [ideas.md](notes/ideas.md)) |
| [notes/images/](notes/images/) | diagrams referenced while studying |

The `.py` files stay at the top level because imports are flat (`from player import *`) and the course tests run `main.py` from this folder.

## How objects reach the game loop

```
Class.containers = (groups...)    set in main.py before any object exists
        │
Class(...)                        CircleShape.__init__ adds the new object to those groups
        │
updatable.update(dt)              every frame: player, asteroid field, asteroids, shots
drawable → d.draw(screen)         every frame: player, asteroids, shots
```
