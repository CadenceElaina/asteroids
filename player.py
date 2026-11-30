from constants import *
from circleshape import *
from shot import Shot

# key pressed
# |
# A / D -> rotate(dt) -> self.rotation += 300 * dt
# |
# W / S -> move(dt)
#            \Vector2(0,1).rotate(self.rotation) -> builds a direction arrow from that number
#               \draw() -> triangle()

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation) # length-1 arrow pointing down on screen turned b angle degrees (y is down)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5 # 13.3 px - the facing arrow turned 90 more degrees, so it points out the ship's right side
        a = self.position + forward * self.radius # center + 20px (nose) forward
        b = self.position - forward * self.radius - right # center - 20px forward to the back then ~13.3 px to the right
        c = self.position - forward * self.radius + right # same spot at the back, then +13.3px right
        return [a, b, c] # c --- b
                        #   \ p /  center p
                        #     a

    def draw(self, screen) -> None:
        # LINE_WIDTH: how thick the line is
        # self.triangle() creates the triangles positions for point a b c of the triangle
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        # rotate either right (+dt) or left (-dt)
        # PLAYER_TURN_SPEED * dt is degrees per second * seconds = degrees / frame
        # 60 fps ~ each frame: dt ~300 * 0.0167 ~ 5 degrees
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        # each update reduce time until player can shoot again
        self.shoot_timer -= dt # Should this be the min max of 0 and shoot_timer? so it never goes negative?

        keys = pygame.key.get_pressed()
         # Is Pygame getting any key presses?
         # print(keys[pygame.K_w], keys[pygame.K_a])
         # each direction accepts WASD or the matchingarrow key

        # A Key (left)
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(dt * -1)

        # W Key (up)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)

        # S Key (down)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(dt * -1) #negate to move backwards

        # D Key (right)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)

        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        # 1. build the facing arrow (length 1) 2. multiply it by PLAYER_SPEED * dt (200 px/s x 0.0167 s ~ 3.3px) length becomes how far to go this frame. 3. Add to self.position
        unit_vector = pygame.Vector2(0, 1) # y offsets move down, negative ones go up. (reversed usual Cartesian y-direction)
        # vector.rotate() returns a new vector - doesnt modify the original
        rotated_vector = unit_vector.rotate(self.rotation) # rotate that vector by player's rotation - pointing in the same direction as the player.
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt # multiply the vector by PLAYER_SPEED * dt, so that the vector is the length the player should move during this frame.
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        s = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0,1)
        rotated_vector =  unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        s.velocity = rotated_with_speed_vector
