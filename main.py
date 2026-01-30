import pygame
from constants import *
from logger import log_state

VERSION = pygame.version.ver

def main():
    print(f"Starting Asteroids with pygame: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
        log_state()
        screen.fill("black")
        pygame.display.flip()        


if __name__ == "__main__":
    main()
