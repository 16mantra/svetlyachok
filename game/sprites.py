"""Картинки игры. Рисуются кодом один раз при запуске, файлы не нужны."""

import math
import random

import pygame

from game.settings import (BODY_COLOR, DROP_COLOR, DROP_SIZE, DRY_LEAF_COLOR,
                           DRY_LEAF_DARK_COLOR, DRY_LEAF_LIGHT_COLOR, GLOW_COLOR, HEIGHT,
                           LEAF_COLOR, LEAF_DARK_COLOR, LEAF_LIGHT_COLOR, PLAYER_COLOR,
                           SKY_BOTTOM_COLOR, SKY_TOP_COLOR, STAR_COUNT, WIDTH, WING_COLOR)


def mix(color1: tuple, color2: tuple, t: float) -> tuple:
    """Цвет между ``color1`` (t = 0) и ``color2`` (t = 1)."""
    return tuple(round(a + (b - a) * t) for a, b in zip(color1, color2))


def make_background() -> pygame.Surface:
    """Ночное небо: плавный переход от тёмного верха к светлому низу."""
    surface = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        color = mix(SKY_TOP_COLOR, SKY_BOTTOM_COLOR, y / HEIGHT)
        pygame.draw.line(surface, color, (0, y), (WIDTH, y))
    return surface


def make_stars(rng: random.Random, count: int = STAR_COUNT) -> list:
    """Список звёзд ``(x, y, радиус, яркость)`` в случайных местах экрана."""
    return [(rng.randint(0, WIDTH), rng.randint(0, HEIGHT),
             rng.choice((1, 1, 1, 2)), rng.randint(90, 255))
            for _ in range(count)]


def make_glow(radius: int) -> pygame.Surface:
    """Мягкое свечение: круги от прозрачного края к яркому центру."""
    surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    for r in range(radius, 0, -2):
        alpha = round(150 * (1 - r / radius) ** 2)
        pygame.draw.circle(surface, (*GLOW_COLOR, alpha), (radius, radius), r)
    return surface


def make_firefly() -> pygame.Surface:
    """Светлячок: прозрачные крылья, тёмная голова и светящееся брюшко."""
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (*WING_COLOR, 110), (3, 8, 17, 12))     # левое крыло
    pygame.draw.ellipse(surface, (*WING_COLOR, 110), (20, 8, 17, 12))    # правое крыло
    pygame.draw.ellipse(surface, PLAYER_COLOR, (13, 17, 14, 18))         # брюшко
    pygame.draw.ellipse(surface, (255, 255, 220), (16, 23, 8, 9))        # блик
    pygame.draw.circle(surface, BODY_COLOR, (20, 13), 6)                 # голова
    pygame.draw.line(surface, BODY_COLOR, (18, 8), (14, 2), 2)           # усики
    pygame.draw.line(surface, BODY_COLOR, (22, 8), (26, 2), 2)
    return surface


def leaf_outline(width: int, height: int, steps: int = 16) -> list:
    """Точки контура листа: две дуги, сходящиеся в острые концы."""
    top = [(4 + width * i / steps, height / 2 - math.sin(math.pi * i / steps) * height / 2)
           for i in range(steps + 1)]
    bottom = [(x, height - y) for x, y in reversed(top)]
    return top + bottom


def make_leaf(width: int, dry: bool = False) -> pygame.Surface:
    """Лист шириной ``width``: тень снизу, острые концы и жилка посередине.

    Сухой лист (``dry=True``) — коричневый.
    """
    if dry:
        color, light, dark = DRY_LEAF_COLOR, DRY_LEAF_LIGHT_COLOR, DRY_LEAF_DARK_COLOR
    else:
        color, light, dark = LEAF_COLOR, LEAF_LIGHT_COLOR, LEAF_DARK_COLOR
    height = 16
    surface = pygame.Surface((width + 8, height + 4), pygame.SRCALPHA)
    shadow = [(x, y + 3) for x, y in leaf_outline(width, height)]
    pygame.draw.polygon(surface, dark, shadow)
    pygame.draw.polygon(surface, color, leaf_outline(width, height))
    pygame.draw.polygon(surface, light, leaf_outline(width, height // 2))   # блик
    middle = height // 2
    pygame.draw.line(surface, dark, (8, middle), (width, middle), 2)       # жилка
    return surface


def make_drop() -> pygame.Surface:
    """Капля росы: голубой круг с острым верхом и белым бликом."""
    size = DROP_SIZE
    surface = pygame.Surface((size, size + 6), pygame.SRCALPHA)
    pygame.draw.circle(surface, DROP_COLOR, (size // 2, size // 2 + 6), size // 2)
    pygame.draw.polygon(surface, DROP_COLOR, [(size // 2, 0), (1, size // 2 + 4),
                                              (size - 1, size // 2 + 4)])
    pygame.draw.circle(surface, (255, 255, 255), (size // 2 - 2, size // 2 + 4), 2)
    return surface
