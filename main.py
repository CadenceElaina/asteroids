import pygame
from pygame.constants import SRCALPHA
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
    title_font = pygame.font.SysFont("roboto", 72)
    stat_font = pygame.font.SysFont("roboto", 40)
    hint_font = pygame.font.SysFont("roboto", 30)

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

    # DIM LAYER
    dim_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), SRCALPHA )
    dim_overlay.fill((0,0,0,DIM_ALPHA))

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
        score_surface = font.render(f"SCORE: {score:.0f}", True, "white")

        # SHOW TIMER AND POSITION DURING GAME
        screen.blit(timer_surface, (20,20))
        screen.blit(pos_x_surface, (20,45))
        screen.blit(pos_y_surface, (20,70))
        screen.blit(score_surface, (20,95))

        # HANDLE GAME OVER
        if game_over:
            screen.blit(dim_overlay, (0,0))

            # Panel + border + background
            panel = pygame.Rect(0,0,PANEL_WIDTH ,PANEL_HEIGHT)
            panel.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            pygame.draw.rect(screen, DEEP_TEAL, panel, border_radius=12)
            pygame.draw.rect(screen, EMBER, panel, LINE_WIDTH, border_radius=12)

            # Text surfaces: font.render(text, antialias, color)
            title_surface = title_font.render("GAME OVER", True, CORAL)
            time_label_surface = stat_font.render("Time", True,MUTED)
            time_value_surface = stat_font.render(f"{minutes:02d}:{seconds:02d}", True,"white")
            score_label_surface = stat_font.render("Score", True, MUTED)
            score_value_surface = stat_font.render(f"{score:.0f}",True,
            "white")
            hint_surface = hint_font.render("ENTER to replay, Q to quit", True, "white")

            # Text rects: positioned from the panel's edges
            title_rect = title_surface.get_rect(center=(panel.centerx,
            panel.top + 60))

            time_y = panel.top + 145
            time_label_rect = time_label_surface.get_rect(midleft=(panel.left + 110,time_y))
            time_value_rect = time_value_surface.get_rect(midright=(panel.right - 110,time_y))

            score_y = panel.top + 190
            score_label_rect = score_label_surface.get_rect(midleft=(panel.left + 110, score_y))
            score_value_rect = score_value_surface.get_rect(midright=(panel.right - 110, score_y))

            hint_rect = hint_surface.get_rect(center=(panel.centerx,
            panel.bottom - 35))

            # Divider under title: draw.line(surface, color, start_point, end_point, width)
            pygame.draw.line(screen, EMBER, (panel.left+60, panel.top + 105), (panel.right-60, panel.top+105), LINE_WIDTH)
            # Blits: surface + rect => text on the panel
            screen.blit(title_surface, title_rect)
            screen.blit(time_label_surface, time_label_rect)
            screen.blit(time_value_surface, time_value_rect)
            screen.blit(score_label_surface, score_label_rect)
            screen.blit(score_value_surface, score_value_rect)
            screen.blit(hint_surface, hint_rect)

        # UPDATE DELTA TIME AND DISPLAY
        pygame.display.flip() #Update the full display Surface to the screen
        dt = clock.tick(60) / 1000
        # tick(framerate=0) -> miliseconds - called once per frame. Computes how many milliseconds have passed since the previous call.
        # print(dt)


if __name__ == "__main__":
    while main():
        pass
