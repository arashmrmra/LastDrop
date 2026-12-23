import pygame

from settings import WORLD_WIDTH, WORLD_HEIGHT


class World:
    def __init__(self):
        self.width = WORLD_WIDTH
        self.height = WORLD_HEIGHT

    def draw(self, screen, camera):
        grid_size = 64
        grid_color = (90, 100, 90)

        for x in range(0, self.width + 1, grid_size):
            screen_x = round(x - camera.offset.x)

            pygame.draw.line(
                screen,
                grid_color,
                (screen_x, 0),
                (screen_x, screen.get_height())
            )

        for y in range(0, self.height + 1, grid_size):
            screen_y = round(y - camera.offset.y)

            pygame.draw.line(
                screen,
                grid_color,
                (0, screen_y),
                (screen.get_width(), screen_y)
            )
        
        