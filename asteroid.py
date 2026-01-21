import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # 1: Kill the asteroid immediately
        self.kill()

        # 2: If too small, we're done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3: Log the event
        log_event("asteroid_split")

        # 4: Generate random angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # 5: Create first new velocity vector (rotated by angle)
        first_velocity = self.velocity.rotate(angle)

        # 6: Create second new velocity vector (rotated by -angle)
        second_velocity = self.velocity.rotate(-angle)

        # 7: Create new radius for the two new asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 8: Create 2 new asteroids at the current position with the new radius
        first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

        first_asteroid.velocity = first_velocity * 1.2
        second_asteroid_velocity = second_velocity * 1.2
