class Collision:

    @staticmethod
    def resolve_x(player, obstacles):
        for obstacle in obstacles:
            if not obstacle["solid"]:
                continue

            rect = obstacle["rect"]

            if player.rect.colliderect(rect):
                if player.velocity.x > 0:
                    player.rect.right = rect.left

                elif player.velocity.x < 0:
                    player.rect.left = rect.right

                player.position.x = player.rect.x

    @staticmethod
    def resolve_y(player, obstacles):
        for obstacle in obstacles:
            if not obstacle["solid"]:
                continue

            rect = obstacle["rect"]

            if player.rect.colliderect(rect):
                if player.velocity.y > 0:
                    player.rect.bottom = rect.top

                elif player.velocity.y < 0:
                    player.rect.top = rect.bottom

                player.position.y = player.rect.y