from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        old_radius = self.radius

        if old_radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        pos_angle = self.velocity.rotate(angle)
        neg_angle = self.velocity.rotate(-angle)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        new_stroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_stroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_stroid1.velocity = pos_angle
        new_stroid2.velocity = neg_angle
