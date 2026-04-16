from circleshape import CircleShape 
from constants import LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, ASTEROID_MIN_RADIUS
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
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        radius = self.radius - ASTEROID_MIN_RADIUS
        astroid1 = Asteroid(self.position.x, self.position.y, radius)
        astroid1.velocity = self.velocity.rotate(angle) * 1.2
        astroid2 = Asteroid(self.position.x, self.position.y, radius)
        astroid2.velocity = self.velocity.rotate(-angle) * 1.2
        

        
