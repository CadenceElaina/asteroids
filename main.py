from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from logger import log_state
import pygame

def main():
    # add option to display hitbox or not at menu - log high scores / history locally
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0 # delta time

    updatable = pygame.sprite.Group() # holds all objects that can be updated
    drawable = pygame.sprite.Group() # holds all the objects that can be drawn
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    # Asteroid.containers(asteroids, updatable, drawable) lol why was i stuck on this
    # containers is a CLASS attribute: set once on the class, shared by every instance.
    # It answers "which groups should a new object join?" CircleShape.__init__ reads it
    # (circleshape.py:8-9), so every Asteroid created later, even inside AsteroidField,
    # joins these three groups automatically. Must be set before any Asteroid exists.
    Asteroid.containers = (asteroids, updatable,drawable)

    # The field only spawns asteroids; it has nothing to draw and is not an asteroid,
    # so it only joins updatable.
    AsteroidField.containers = (updatable,)

    # Creating it runs AsteroidField.__init__, which calls
    # Sprite.__init__(self, self.containers) and adds the field to updatable.
    # From then on updatable holds a reference to it, so updatable.update(dt) in the
    # loop below calls the field's update() every frame. That reference keeps the
    # field alive, which is why this variable is never used again.
    asteroid_field = AsteroidField()


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player.draw(screen)
        # Calls update(dt) on every member: player (keys), field (spawn timer), asteroids (move).
        updatable.update(dt)
        # Draws every member: player and asteroids. The field is not in drawable.
        for d in drawable:
            d.draw(screen)
        pygame.display.flip() #Update the full display Surface to the screen
        dt = clock.tick(60) / 1000
        # tick(framerate=0) -> miliseconds - called once per frame. Computes how many milliseconds have passed since the previous call.
        # print(dt)



if __name__ == "__main__":
    main()
