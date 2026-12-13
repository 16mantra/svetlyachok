"""Отрисовка кадра игры."""

import pygame

from game.game import Game
from game.settings import (BG_COLOR, GLOW_COLOR, HEIGHT, LEAF_COLOR, PLAYER_COLOR,
                           TEXT_COLOR, WIDTH)


class Renderer:
    """Рисует игру на экране.

    Args:
        screen: Поверхность окна.
        font: Шрифт для надписей.
    """

    def __init__(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        self.screen = screen
        self.font = font

    def draw(self, game: Game) -> None:
        """Нарисовать кадр: фон, листья, светлячка и надписи."""
        self.screen.fill(BG_COLOR)
        for leaf in game.leaves:
            pygame.draw.ellipse(self.screen, LEAF_COLOR, leaf.inflate(6, 4))
        center = game.player.rect.center
        pygame.draw.circle(self.screen, GLOW_COLOR, center, 22)   # свечение
        pygame.draw.circle(self.screen, PLAYER_COLOR, center, 14)
        self.draw_text(f"Очки: {game.score}   Попытки: {game.attempts_left}", (12, 10))
        if game.game_over:
            self.draw_game_over(game)

    def draw_text(self, text: str, pos: tuple) -> None:
        """Вывести строку текста, левый верхний угол в ``pos``."""
        self.screen.blit(self.font.render(text, True, TEXT_COLOR), pos)

    def draw_game_over(self, game: Game) -> None:
        """Нарисовать экран конца игры по центру."""
        lines = ["Игра окончена", f"{game.player_name}: {game.score} очков",
                 "R — заново, Esc — выход"]
        for i, line in enumerate(lines):
            text = self.font.render(line, True, TEXT_COLOR)
            self.screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40 + i * 40)))
