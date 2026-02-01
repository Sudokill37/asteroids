import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
VERSION = pygame.version.ver

def main():
    print(f"Starting Asteroids with pygame: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0



    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, drawable, updatable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
        log_state()
        screen.fill("black")
        updatable.update(dt)

        for ast in asteroids:
           for shot in shots:
               if ast.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    ast.split()

           if ast.collides_with(player):
               log_event("player_hit")
               print("Game over!")
               sys.exit()

        for drawable_object in drawable:
            drawable_object.draw(screen)
        
        # player.draw(screen)
        pygame.display.flip()      
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
