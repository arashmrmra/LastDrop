import pygame

from settings import (
    WIDTH,
    HEIGHT,
    FPS,
    WINDOW_TITLE,
    BACKGROUND_COLOR
)
from src.player import Player

class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        pygame.display.set_caption(WINDOW_TITLE)

        self.player = Player(100, 100)

        self.clock = pygame.time.Clock()
        
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        self.player.update(dt)

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)

        self.player.draw(self.screen)

        pygame.display.flip()
    
    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000

            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()