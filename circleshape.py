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

    def collides_with(self, other) -> bool:
        # take another circle shape and return T or F
        # Calculate distance between centers, radius of each circle, and if distance is <= r1+r2 the circles are colliding
        r1 = self.radius
        r2 = other.radius
        distance = self.position.distance_to(other.position)
        return (distance <= r1+r2)

    def draw(self, screen: pygame.Surface) -> None:
        # Must override
        pass

    def update(self, dt: float) -> None:
        # Must override
        pass
