from constants import *
from circleshape import *

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        # A Key (left)
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(dt*-1)

        # W Key (up)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)

        # S Key (down)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(dt*-1) #negate to move backwards

        # D Key (right)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1) # y offsets move down, negative ones go up. (reversed usual Cartesian y-direction)
        # vector.rotate() returns a new vector - doesnt modify the original
        rotated_vector = unit_vector.rotate(self.rotation) # rotate that vector by player's rotation - pointing in the same direction as the player.
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt # multiply the vector by PLAYER_SPEED * dt, so that the vector is the length the player should move during this frame.
        self.position += rotated_with_speed_vector
