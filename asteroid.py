import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        
        pygame.draw.circle(screen, "white", self.position, self.radius, width = LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        log_event("asteroid_split")
        radius = self.radius
        
        vector = self.velocity
        position = self.position
        self.kill()

        if radius == ASTEROID_MIN_RADIUS:
            return

        
        deflection = random.uniform(20, 50)
        vector_right = vector.rotate(deflection)
        vector_left = vector.rotate(-deflection)

        new_radius = radius - ASTEROID_MIN_RADIUS
        

        asteroid_left = Asteroid(position.x, position.y, new_radius)
        asteroid_left.velocity = 1.2 * vector_left
        asteroid_right = Asteroid(position.x, position.y, new_radius)
        asteroid_right.velocity = 1.2 * vector_right

