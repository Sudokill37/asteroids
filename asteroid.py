import random
import pygame
from logger import *
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        kind = self.radius / ASTEROID_MIN_RADIUS
        kind -= 1
        if kind <= 0:
            self.kill()
            return
        log_event("asteroid_split")
        child_asteroid_1 = Asteroid(self.position.x, self.position.y, ASTEROID_MIN_RADIUS * kind)
        child_asteroid_2 = Asteroid(self.position.x, self.position.y, ASTEROID_MIN_RADIUS * kind)
        angle = random.uniform(20, 50)
        child_asteroid_1.velocity = self.velocity.rotate(angle)
        child_asteroid_2.velocity = self.velocity.rotate(-angle)
        self.kill()