from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from logger import log_state, log_event

import pygame
import sys

def main():
    # add option to display hitbox or not at menu - log high scores / history locally
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock  = pygame.time.Clock()
    font = pygame.font.SysFont("roboto", 30)
    dt = 0.0 # delta time

    updatable = pygame.sprite.Group() # holds all objects that can be updated
    drawable = pygame.sprite.Group() # holds all the objects that can be drawn
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    # containers = class attribute: which groups every new instance joins (read in CircleShape.__init__)
    # set it before creating any instance
    Asteroid.containers = (asteroids, updatable,drawable)
    # field spawns asteroids, nothing to draw, so updatable only
    AsteroidField.containers = (updatable,)
    # __init__ adds the field to updatable; the group keeps it alive, so the variable goes unused
    asteroid_field = AsteroidField()

    # set a class attribute shared by every AsteroidField
    # runs __init__ astroidfield.py:37-39
    # pygame.sprite.Sprite.__init__(self, self.containers)

    # GAME META DATA
    play_time_seconds = 0.0
    score = 0.0
    score_multiplier = 1.0
    asteroids_shot = 0

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    # GAME LOOP
    while True:
        # LOGGING & PROGRAM END STATES
        log_state()
        for event in pygame.event.get():
            # IF I HIT X BUTTON IN WINDOW
            if event.type == pygame.QUIT:
                return

        # BACKGROUND
        screen.fill("black")
        player.draw(screen)

        # HANDLE UPDATABLE AND DRAWABLE GROUPS
        #updatable.update(dt) # player (keys), field (spawn timer), asteroids (move)
        #
        updatable.update(dt)
        play_time_seconds += dt
        score += dt * POINTS_PER_SECOND * score_multiplier

        # HANDLE COLLISIONS: right after the update step, per the assignment
        for a in asteroids:
            if player.collides_with(a):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for d in drawable: # player and asteroids
            d.draw(screen)

        # VARIABLES FOR TEXT ON SCREEN
        minutes = int(play_time_seconds // 60)
        seconds = int(play_time_seconds % 60)
        player_pos_x = player.position.x
        player_pos_y = player.position.y

        # SURFACES
        timer_surface = font.render(f"{minutes:02d}:{seconds:02d}", True, "white")
        pos_x_surface = font.render(f"X: {player_pos_x:.0f}", True, "white")
        pos_y_surface = font.render(f"Y: {player_pos_y:.0f}", True, "white")
        score_surface = font.render(f"SCORE: {score:.0f}", True, "white")

        # SHOW TIMER AND POSITION
        screen.blit(timer_surface, (20,20))
        screen.blit(pos_x_surface, (20,45))
        screen.blit(pos_y_surface, (20,70))
        screen.blit(score_surface, (20,95))

        # UPDATE DELTA TIME AND DISPLAY
        pygame.display.flip() #Update the full display Surface to the screen
        dt = clock.tick(60) / 1000
        # tick(framerate=0) -> miliseconds - called once per frame. Computes how many milliseconds have passed since the previous call.
        # print(dt)



if __name__ == "__main__":
    main()
