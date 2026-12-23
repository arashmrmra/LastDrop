import pygame

from settings import (
    WIDTH,
    HEIGHT,
    FPS,
    WINDOW_TITLE,
    BACKGROUND_COLOR,
    PLAYER_COLOR
)
from src.player import Player
from src.camera import Camera
from src.world  import World

class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        pygame.display.set_caption(WINDOW_TITLE)

        self.world = World()

        self.player = Player(100, 100)

        self.camera = Camera(WIDTH, HEIGHT)

        self.clock = pygame.time.Clock()
        
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        self.player.update(dt, self.world.obstacles)
        self.camera.update(self.player)

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)

        self.world.draw(self.screen, self.camera)

        player_screen_rect = self.camera.apply(
            self.player.rect
        )

        pygame.draw.rect(
            self.screen,
            PLAYER_COLOR,
            player_screen_rect
        )

        pygame.display.flip()
    
    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000

            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()