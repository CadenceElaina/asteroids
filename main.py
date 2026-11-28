from constants import *
from player import *
from logger import log_state
import pygame

def main():
    # add option to display hitbox or not at menu - log high scores / history locally
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0 # delta time
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player.draw(screen)
        player.update(dt)
        pygame.display.flip() #Update the full display Surface to the screen
        dt = clock.tick(60) / 1000
        # tick(framerate=0) -> miliseconds - called once per frame. Computes how many milliseconds have passed since the previous call.
        # print(dt)



if __name__ == "__main__":
    main()
