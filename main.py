import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Initialize Player.containers
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Initialize Player instance
    p = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    updatable.add(p)
    drawable.add(p)
    Player.containers = (updatable, drawable)

    # Initialize AsteroidField containers
    AsteroidField.containers = updatable

    # Initialize AsteroidField instance
    asteroid_field = AsteroidField()

    # Initialize Asteroid group
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    # Initialize Shots group
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type is pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)

        # Log collisions
        for a in asteroids:
            if a.collides_with(p):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if a.collides_with(shot):
                    log_event("asteroid_shot")
                    # Kill shot and asteroid
                    a.split()
                    shot.kill()
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()

        tickey = clock.tick(60)
        dt = tickey / 1000
        # print(dt)


if __name__ == "__main__":
    main()
