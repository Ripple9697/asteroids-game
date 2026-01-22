import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        
    
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius >= ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            one = pygame.math.Vector2.rotate(self.velocity,random_angle)
            two = pygame.math.Vector2.rotate(self.velocity,-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_one = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_one.velocity = one * 1.2
            asteroid_two = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_two.velocity = one * 1.2


        return
