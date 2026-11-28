import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()
        self.position: pygame.Vector2 = pygame.Vector2(x,y)
        # magnitude + direction = velocity
        self.velocity = pygame.Vector2(0,0) # speed in a certain direction of motion 2->, 2<-, 3up, 4down. use z for movement at angles?
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # Must override
        pass

    def update(self, dt: float) -> None:
        # Must override
        pass
