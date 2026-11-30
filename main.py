import pygame
from game.constants import *
from game.sprites.player import *
from game.sprites.asteroid import *
from game.sprites.asteroidfield import *
from game.sprites.shot import *
from game.logger import log_state, log_event


def main():
    # add option to display hitbox or not at menu - log high scores / history locally
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("roboto", 30)
    dt = 0.0 # delta time

    updatable = pygame.sprite.Group() # holds all objects that can be updated
    drawable = pygame.sprite.Group() # holds all the objects that can be drawn
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    # containers = class attribute: which groups every new instance joins (read in CircleShape.__init__)
    # set it before creating any instance
    Asteroid.containers = (asteroids, updatable, drawable)
    # field spawns asteroids, nothing to draw, so updatable only
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    # __init__ adds the field to updatable; the group keeps it alive, so the variable goes unused
    asteroid_field = AsteroidField()

    # set a class attribute shared by every AsteroidField
    # runs __init__ astroidfield.py:37-39
    # pygame.sprite.Sprite.__init__(self, self.containers)

    # GAME META DATA
    play_time_seconds = 0.0
    game_over = False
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
            if event.type == pygame.QUIT: # IF I HIT X BUTTON IN WINDOW
                return False
            # IF GAMES OVER AND WE PRESSED A KEY
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return True # EXIT OUTER FOR LOOP
                if event.key == pygame.K_q:
                    return False # END PROGRAM

        # BACKGROUND
        screen.fill("black")

        # HANDLE UPDATABLE AND DRAWABLE GROUPS
        #updatable.update(dt) # player (keys), field (spawn timer), asteroids (move)
        #
        if not game_over:
            updatable.update(dt)
            play_time_seconds += dt
            score += dt * POINTS_PER_SECOND * score_multiplier

        # HANDLE COLLISIONS
        for a in asteroids:
            if not game_over and player.collides_with(a):
                log_event("player_hit")
                game_over = True
                print("Game over!")
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    asteroids_shot += 1
                    score += POINTS_PER_ASTEROID * score_multiplier # points for the hit, scaled by any active powerup
                    s.kill()
                    # a.kill()
                    a.split() # kill asteroid and split if its Large/Medium sized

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
        game_over_surface = font.render(f"GAME OVER!", True, CORAL)
        game_over_time_surface = font.render(f"TIME {minutes:02d}:{seconds:02d} SURVIVED", True, CORAL)
        score_surface = font.render(f"SCORE: {score:.0f}", True, "white")
        replay_surface = font.render("ENTER to replay, Q to quit.", True, "white")

        # SHOW TIMER AND POSITION DURING GAME
        screen.blit(timer_surface, (20,20))
        screen.blit(pos_x_surface, (20,45))
        screen.blit(pos_y_surface, (20,70))
        screen.blit(score_surface, (20,95))

        # HANDLE GAME OVER
        if game_over:
            # Panel + border + background
            panel = pygame.Rect(0,0,640,130)
            panel.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            pygame.draw.rect(screen, DEEP_TEAL, panel)
            pygame.draw.rect(screen, EMBER, panel, LINE_WIDTH)

            # Text rects
            game_over_rect = game_over_surface.get_rect(center=(panel.centerx, panel.centery - 45))
            time_rect = game_over_time_surface.get_rect(center=(panel.centerx,panel.centery-15))
            score_rect = score_surface.get_rect(center=(panel.centerx, panel.centery + 15))
            replay_rect = replay_surface.get_rect(center=(panel.centerx, panel.centery + 45))

            # Blits : surface + rect => box+text
            screen.blit(game_over_surface, game_over_rect)
            screen.blit(game_over_time_surface, time_rect)
            screen.blit(score_surface, score_rect)
            screen.blit(replay_surface, replay_rect)

        # UPDATE DELTA TIME AND DISPLAY
        pygame.display.flip() #Update the full display Surface to the screen
        dt = clock.tick(60) / 1000
        # tick(framerate=0) -> miliseconds - called once per frame. Computes how many milliseconds have passed since the previous call.
        # print(dt)


if __name__ == "__main__":
    while main():
        pass
