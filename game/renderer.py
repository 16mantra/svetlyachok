"""Отрисовка кадра игры."""

import math
import random

import pygame

from game.game import Game
from game.settings import (ACCENT_COLOR, HEIGHT, PANEL_COLOR, STAR_COLOR, TEXT_COLOR,
                           WIDTH)
from game.sprites import (make_background, make_drop, make_firefly, make_glow, make_leaf,
                          make_stars)

HINT_FRAMES = 180       # сколько кадров в начале показывать подсказку (3 секунды)


class Renderer:
    """Рисует игру на экране.

    Картинки создаются один раз в конструкторе, а в каждом кадре только
    выводятся на экран.

    Args:
        screen: Поверхность окна.
    """

    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen
        self.font = pygame.font.Font(None, 30)
        self.big_font = pygame.font.Font(None, 56)
        self.background = make_background()
        self.stars = make_stars(random.Random(42))
        self.firefly = make_firefly()
        self.glow = make_glow(56)
        self.drop = make_drop()
        self.leaf_sprites = {}
        self.frame = 0

    def leaf_sprite(self, width: int, dry: bool = False) -> pygame.Surface:
        """Картинка листа нужной ширины и цвета (рисуется один раз и запоминается)."""
        key = (width, dry)
        if key not in self.leaf_sprites:
            self.leaf_sprites[key] = make_leaf(width, dry)
        return self.leaf_sprites[key]

    def draw(self, game: Game, record: int = 0) -> None:
        """Нарисовать кадр: небо, листья, светлячка и надписи.

        Args:
            game: Текущая игра.
            record: Лучший результат игрока из прошлых игр.
        """
        self.frame += 1
        self.screen.blit(self.background, (0, 0))
        self.draw_stars(game.round_height)
        for leaf in game.leaves:
            sprite = self.leaf_sprite(leaf.width, leaf.kind == "dry")
            self.screen.blit(sprite, (leaf.x - 4, leaf.y - 2))
        for drop in game.drops:
            bob = round(3 * math.sin(self.frame / 12 + drop.x))    # капля покачивается
            self.screen.blit(self.drop, (drop.x, drop.y - 6 + bob))
        self.draw_firefly(game.player.rect.center)
        self.draw_hud(game, record)
        if game.game_over:
            self.draw_game_over(game, record)
        elif self.frame < HINT_FRAMES:
            self.draw_centered("Стрелки или A / D — лететь", self.font, HEIGHT - 70)

    def draw_stars(self, height: float) -> None:
        """Звёзды медленно уезжают вниз, когда светлячок поднимается."""
        for x, y, radius, brightness in self.stars:
            y = (y + height * 0.1) % HEIGHT
            color = tuple(round(c * brightness / 255) for c in STAR_COLOR)
            pygame.draw.circle(self.screen, color, (x, round(y)), radius)

    def draw_firefly(self, center: tuple) -> None:
        """Светлячок с мерцающим свечением вокруг."""
        self.glow.set_alpha(round(190 + 60 * math.sin(self.frame / 8)))
        self.screen.blit(self.glow, self.glow.get_rect(center=center))
        self.screen.blit(self.firefly, self.firefly.get_rect(center=center))

    def draw_panel(self, rect: pygame.Rect) -> None:
        """Полупрозрачная подложка со скруглёнными углами."""
        panel = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(panel, PANEL_COLOR, panel.get_rect(), border_radius=12)
        pygame.draw.rect(panel, (*ACCENT_COLOR, 90), panel.get_rect(), width=2, border_radius=12)
        self.screen.blit(panel, rect)

    def draw_text(self, text: str, pos: tuple, color: tuple = TEXT_COLOR) -> None:
        """Вывести строку текста, левый верхний угол в ``pos``."""
        self.screen.blit(self.font.render(text, True, color), pos)

    def draw_centered(self, text: str, font: pygame.font.Font, y: int,
                      color: tuple = TEXT_COLOR) -> None:
        """Вывести строку по центру экрана на высоте ``y``."""
        image = font.render(text, True, color)
        self.screen.blit(image, image.get_rect(center=(WIDTH // 2, y)))

    def draw_hud(self, game: Game, record: int) -> None:
        """Верхняя панель: очки, рекорд и оставшиеся попытки огоньками."""
        self.draw_panel(pygame.Rect(8, 8, WIDTH - 16, 40))
        self.draw_text(f"Очки: {game.score}", (20, 18), ACCENT_COLOR)
        self.draw_text(f"Рекорд: {max(record, game.score)}", (170, 18))
        for i in range(game.attempts):
            color = ACCENT_COLOR if i < game.attempts_left else (70, 70, 90)
            pygame.draw.circle(self.screen, color, (WIDTH - 30 - i * 22, 28), 7)

    def draw_game_over(self, game: Game, record: int) -> None:
        """Экран конца игры: затемнение и карточка с результатом."""
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 120))
        self.screen.blit(shade, (0, 0))
        self.draw_panel(pygame.Rect(50, HEIGHT // 2 - 120, WIDTH - 100, 250))
        top = HEIGHT // 2 - 80
        self.draw_centered("Игра окончена", self.big_font, top, ACCENT_COLOR)
        self.draw_centered(f"{game.player_name}: {game.score} очков", self.font, top + 55)
        if game.score > record:
            self.draw_centered("Новый рекорд!", self.font, top + 90, ACCENT_COLOR)
        else:
            self.draw_centered(f"Рекорд: {record}", self.font, top + 90)
        self.draw_centered(f"Капель росы: {game.drops_collected}", self.font, top + 125)
        self.draw_centered("R — заново, Esc — выход", self.font, top + 165)
