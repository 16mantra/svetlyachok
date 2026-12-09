"""Механики уровня: листья, приземление и сдвиг камеры."""

import random

import pygame

from game.player import Player
from game.settings import HEIGHT, LEAF_HEIGHT, WIDTH


class LeafField:
    """Листья на экране: создаёт новые сверху и убирает ушедшие вниз.

    Args:
        settings: Параметры сложности из ``DIFFICULTIES``.
        rng: Генератор случайных чисел.
    """

    def __init__(self, settings: dict, rng: random.Random) -> None:
        self.settings = settings
        self.rng = rng
        start = pygame.Rect(WIDTH // 2 - 60, HEIGHT - 40, 120, LEAF_HEIGHT)
        self.leaves = [start]
        self.fill()

    @property
    def start(self) -> pygame.Rect:
        """Самый нижний лист, с него начинается попытка."""
        return self.leaves[0]

    def add_leaf(self) -> None:
        """Добавить лист выше самого верхнего."""
        gap = self.rng.randint(self.settings["min_gap"], self.settings["max_gap"])
        width = self.settings["leaf_width"]
        x = self.rng.randint(0, WIDTH - width)
        y = self.leaves[-1].top - gap
        self.leaves.append(pygame.Rect(x, y, width, LEAF_HEIGHT))

    def fill(self) -> None:
        """Убрать листья ниже экрана и достроить новые до верха."""
        self.leaves = [leaf for leaf in self.leaves if leaf.top < HEIGHT]
        while self.leaves[-1].top > 0:
            self.add_leaf()

    def shift(self, dy: float) -> None:
        """Сдвинуть все листья вниз на ``dy`` пикселей."""
        for leaf in self.leaves:
            leaf.y += dy


def find_landing(player: Player, leaves: list) -> pygame.Rect | None:
    """Найти лист, на который светлячок приземлился в этом кадре.

    Приземление считается, только если светлячок падает и в этом кадре
    пересёк верх листа.
    """
    if player.vy <= 0:
        return None
    rect = player.rect
    for leaf in leaves:
        if (rect.right > leaf.left and rect.left < leaf.right
                and player.prev_bottom <= leaf.top <= rect.bottom):
            return leaf
    return None


def camera_shift(player: Player) -> float:
    """На сколько сдвинуть мир вниз, чтобы светлячок не ушёл выше трети экрана."""
    limit = HEIGHT / 3
    return max(0.0, limit - player.y)
