import pygame
from .settings import WIDTH


class Pickup(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((35, 35), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 220, 0), (17, 17), 16)
        pygame.draw.circle(self.image, (255, 255, 255), (17, 17), 8)

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.y = -50

    def update(self):
        self.rect.y += 5

        if self.rect.top > 750:
            self.kill()