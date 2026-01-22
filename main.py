import pygame
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    #Player.containers = (updatable,drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable,updatable)
    player1 = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    Asteroid_field = AsteroidField()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        updatable.update(dt)
        
        for roids in asteroids:
            if roids.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for roids in asteroids:
            for shot in shots:
                if shot.collides_with(roids):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(shot)
                    #pygame.sprite.Sprite.kill(roids)
                    roids.split()
                    

        #player1.draw(screen)
        for thing in drawable:
            thing.draw(screen)
        #player1.update(dt)

        #for thing in updatable:
        #    thing.update(dt)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
