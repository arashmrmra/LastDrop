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
class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        pygame.display.set_caption(WINDOW_TITLE)

        self.player = Player(100, 100)

        self.camera = Camera(WIDTH, HEIGHT)

        self.clock = pygame.time.Clock()
        
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        self.player.update(dt)
        self.camera.update(self.player)

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)

        # Draw vertical grid lines
        for x in range(0, 2000, 64):
            screen_x = round(x - self.camera.offset.x)

            pygame.draw.line(
                self.screen,
                (90, 100, 90),
                (screen_x, 0),
                (screen_x, HEIGHT)
            )

        # Draw horizontal grid lines
        for y in range(0, 2000, 64):
            screen_y = round(y - self.camera.offset.y)

            pygame.draw.line(
                self.screen,
                (90, 100, 90),
                (0, screen_y),
                (WIDTH, screen_y)
            )

        # Draw player
        player_screen_rect = self.camera.apply(self.player.rect)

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