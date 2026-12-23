import pygame

from settings import WORLD_WIDTH, WORLD_HEIGHT


class World:
    def __init__(self):
        self.width = WORLD_WIDTH
        self.height = WORLD_HEIGHT

        self.obstacles = [
            {
                "rect": pygame.Rect(500, 500, 100, 100),
                "solid": True
            },
            {
                "rect": pygame.Rect(800, 600, 150, 100),
                "solid": True
            },
            {
                "rect": pygame.Rect(1200, 900, 200, 120),
                "solid": True
            }
        ]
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
        
        for obstacles in self.obstacles:
            if not obstacles["solid"]:
                continue

            obstacles_screen_rect = camera.apply(
                obstacles["rect"]
            )

            pygame.draw.rect(
                screen,
                (130, 130, 140),
                obstacles_screen_rect
            )
            