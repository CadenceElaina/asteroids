# Asteroids

An Asteroids-style game in pygame, built through the Boot.dev course.

Run it with `uv run main.py`. W and S move the ship forward and back, A and D turn it.

## Files

| file | what it holds |
|---|---|
| [main.py](main.py) | sets up the window and sprite groups, then runs the game loop |
| [constants.py](constants.py) | screen size, speeds, radii, spawn rate |
| [circleshape.py](circleshape.py) | `CircleShape`, the base class every game object inherits from |
| [player.py](player.py) | `Player`: the triangle ship, turning and moving |
| [asteroid.py](asteroid.py) | `Asteroid`: a circle moving in a straight line |
| [asteroidfield.py](asteroidfield.py) | `AsteroidField`: spawns asteroids at the screen edges (course-provided) |
| [logger.py](logger.py) | course-provided; writes `game_state.jsonl` for the Boot.dev tests (that log is gitignored) |
| [notes/](notes/) | study notes and diagrams |

The `.py` files stay at the top level because imports are flat (`from player import *`) and the course tests run `main.py` from this folder.

## How objects reach the game loop

```
Class.containers = (groups...)    set in main.py before any object exists
        │
Class(...)                        CircleShape.__init__ adds the new object to those groups
        │
updatable.update(dt)              every frame: player, asteroid field, asteroids
drawable → d.draw(screen)         every frame: player, asteroids
```
