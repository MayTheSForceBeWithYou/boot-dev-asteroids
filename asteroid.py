import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        # Use self.position and self.radius
        pygame.draw.circle(
            screen, "white", self.position, self.radius, width=LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt
