from .circleshape import *
from ..constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from ..logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt


    # Large / Medium Asteroids can split into two smaller asteroids
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return # small asteroid doesnt split
        else:
            log_event("asteroid_split")

            # VELOCITY & RADIUS OF NEW ASTEROIDS
            rand_angle = random.uniform(20,50) # generate rand angle between 20-50
            # Large Asteroid's Velocity rotated by random angle in opposite directions
            a1_vector = self.velocity.rotate(rand_angle)
            a2_vector = self.velocity.rotate(rand_angle * -1)
            new_radius = self.radius - ASTEROID_MIN_RADIUS # calculate new radius for smaller asteroids

            # CREATE NEW SMALLER ASTEROIDS THAT SPLIT FROM LARGER
            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a1.velocity = (a1_vector)*1.2  # smaller faster
            a2 = Asteroid(self.position.x, self.position.y, new_radius)
            a2.velocity = (a2_vector)*1.2
