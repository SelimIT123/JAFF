import pygame
import random
from .settings import ROAD_LEFT, ROAD_RIGHT, ENEMY_SPEED


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((48, 85), pygame.SRCALPHA)
        pygame.draw.rect(
            self.image, (30, 100, 230),
            (5, 5, 38, 75), border_radius=10
        )
        pygame.draw.rect(
            self.image, (100, 200, 255),
            (10, 18, 28, 20), border_radius=5
        )

        self.rect = self.image.get_rect()
        self.rect.centerx = random.randint(ROAD_LEFT + 50, ROAD_RIGHT - 50)
        self.rect.y = -100
        self.speed = ENEMY_SPEED

    def update(self):
        self.rect.y += self.speed

        if self.rect.top > 750:
            self.kill()