import pygame

from settings import (
    PLAYER_SIZE,
    PLAYER_SPEED,
    PLAYER_COLOR,
    WORLD_WIDTH,
    WORLD_HEIGHT
)

class Player:
    def __init__(self, x, y):
        self.position = pygame.Vector2(x, y)

        self.rect = pygame.Rect(
            x, y,
            PLAYER_SIZE,
            PLAYER_SIZE
        )
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_w]:
            direction.y -= 1
        
        if keys[pygame.K_s]:
            direction.y += 1

        if keys[pygame.K_a]: 
            direction.x -= 1
        
        if keys[pygame.K_d]:
            direction.x += 1
        
        if direction.length_squared() > 0:
            direction = direction.normalize()

        self.position += direction * PLAYER_SPEED * dt

        self.position.x = max(0, min(self.position.x, WORLD_WIDTH - PLAYER_SIZE))
        self.position.y = max(0, min(self.position.y, WORLD_HEIGHT - PLAYER_SIZE))
    
        self.rect.topleft = (
            round(self.position.x),
            round(self.position.y)
        )
    
    def draw(self, screen):
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            self.rect
        )