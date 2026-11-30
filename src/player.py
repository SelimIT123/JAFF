import pygame
from .settings import WIDTH, HEIGHT, ROAD_LEFT, ROAD_RIGHT


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((48, 85), pygame.SRCALPHA)

        pygame.draw.rect(
            self.image, (220, 30, 30), (5, 5, 38, 75), border_radius=10
        )
        pygame.draw.rect(
            self.image, (100, 200, 255), (10, 18, 28, 20), border_radius=5
        )
        pygame.draw.rect(
            self.image, (30, 30, 30), (10, 55, 28, 15), border_radius=4
        )

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 30

        self.speed = 5
        self.max_speed = 12

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.speed = min(self.speed + 0.05, self.max_speed)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.speed = max(self.speed - 0.1, 2)

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= 6

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += 6

        self.rect.left = max(self.rect.left, ROAD_LEFT)
        self.rect.right = min(self.rect.right, ROAD_RIGHT)