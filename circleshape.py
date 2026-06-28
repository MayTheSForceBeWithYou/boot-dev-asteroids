from __future__ import annotations
import pygame
from pygame.sprite import AbstractGroup


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[AbstractGroup, ...] = ()

    def __init__(self, x, y, radius):
        # we will be using this later
        super().__init__(*self.containers)

        self.position: pygame.math.Vector2 = pygame.Vector2(x, y)
        self.velocity: pygame.math.Vector2 = pygame.Vector2(0, 0)
        self.radius: float = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other: CircleShape) -> bool:
        # Calculate distance between centers of the circles
        distance: float = self.position.distance_to(other.position)
        return distance <= (self.radius + other.radius)
