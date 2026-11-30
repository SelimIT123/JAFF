import pygame
import random
import json
from pathlib import Path

from .settings import *
from .player import Player
from .enemy import Enemy
from .pickup import Pickup


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 28)
        self.big_font = pygame.font.SysFont("Arial", 55)

        self.player = Player()
        self.enemies = pygame.sprite.Group()
        self.pickups = pygame.sprite.Group()

        self.score = 0
        self.lives = 3
        self.road_offset = 0
        self.state = "menu"

        self.enemy_timer = 0
        self.pickup_timer = 0

        self.high_score_file = Path("high_score.json")
        self.high_score = self.load_high_score()

    def load_high_score(self):
        try:
            with open(self.high_score_file, "r") as file:
                return json.load(file).get("high_score", 0)
        except (FileNotFoundError, json.JSONDecodeError):
            return 0

    def save_high_score(self):
        with open(self.high_score_file, "w") as file:
            json.dump({"high_score": self.high_score}, file)

    def reset(self):
        self.player = Player()
        self.enemies.empty()
        self.pickups.empty()
        self.score = 0
        self.lives = 3
        self.enemy_timer = 0
        self.pickup_timer = 0
        self.state = "playing"

    def draw_road(self):
        self.screen.fill(GREEN)

        pygame.draw.rect(
            self.screen, GRAY,
            (ROAD_LEFT, 0, ROAD_RIGHT - ROAD_LEFT, HEIGHT)
        )

        pygame.draw.line(
            self.screen, WHITE, (ROAD_LEFT, 0),
            (ROAD_LEFT, HEIGHT), 5
        )
        pygame.draw.line(
            self.screen, WHITE, (ROAD_RIGHT, 0),
            (ROAD_RIGHT, HEIGHT), 5
        )

        for y in range(-80, HEIGHT, 80):
            actual_y = (y + self.road_offset) % HEIGHT
            pygame.draw.rect(
                self.screen, WHITE,
                (WIDTH // 2 - 5, actual_y, 10, 40)
            )

    def draw_text(self, text, font, color, x, y):
        image = font.render(text, True, color)
        self.screen.blit(image, (x, y))

    def update_game(self):
        self.player.update()

        self.enemy_timer += 1
        self.pickup_timer += 1

        if self.enemy_timer >= 55:
            self.enemies.add(Enemy())
            self.enemy_timer = 0

        if self.pickup_timer >= 180:
            pickup = Pickup()
            pickup.rect.centerx = random.randint(
                ROAD_LEFT + 40, ROAD_RIGHT - 40
            )
            self.pickups.add(pickup)
            self.pickup_timer = 0

        self.enemies.update()
        self.pickups.update()

        if pygame.sprite.spritecollide(
            self.player, self.enemies, True
        ):
            self.lives -= 1

        if pygame.sprite.spritecollide(
            self.player, self.pickups, True
        ):
            self.score += 50

        self.score += 1
        self.road_offset = (
            self.road_offset + int(self.player.speed)
        ) % 80

        if self.lives <= 0:
            self.state = "game_over"

            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()

    def draw_hud(self):
        self.draw_text(
            f"Score: {self.score}", self.font, WHITE, 20, 20
        )
        self.draw_text(
            f"Lives: {self.lives}", self.font, WHITE, 20, 55
        )
        self.draw_text(
            f"Speed: {int(self.player.speed * 20)} km/h",
            self.font, WHITE, 20, 90
        )

    def run(self):
        running = True

        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if self.state == "menu":
                        if event.key == pygame.K_RETURN:
                            self.reset()

                    elif self.state == "playing":
                        if event.key == pygame.K_ESCAPE:
                            self.state = "pause"

                    elif self.state == "pause":
                        if event.key == pygame.K_ESCAPE:
                            self.state = "playing"

                    elif self.state == "game_over":
                        if event.key == pygame.K_RETURN:
                            self.reset()

            self.draw_road()

            if self.state == "menu":
                self.draw_text(
                    "RACING LEGENDS", self.big_font,
                    YELLOW, 190, 220
                )
                self.draw_text(
                    "Press ENTER to start", self.font,
                    WHITE, 310, 330
                )

            elif self.state == "playing":
                self.update_game()

                self.enemies.draw(self.screen)
                self.pickups.draw(self.screen)
                self.screen.blit(
                    self.player.image, self.player.rect
                )
                self.draw_hud()

            elif self.state == "pause":
                self.draw_text(
                    "PAUSED", self.big_font,
                    YELLOW, 340, 280
                )
                self.draw_text(
                    "Press ESC to continue", self.font,
                    WHITE, 290, 360
                )

            elif self.state == "game_over":
                self.draw_text(
                    "GAME OVER", self.big_font,
                    RED, 270, 220
                )
                self.draw_text(
                    f"Score: {self.score}", self.font,
                    WHITE, 370, 310
                )
                self.draw_text(
                    f"Record: {self.high_score}", self.font,
                    YELLOW, 350, 350
                )
                self.draw_text(
                    "Press ENTER to restart", self.font,
                    WHITE, 280, 420
                )

            pygame.display.flip()

        pygame.quit()