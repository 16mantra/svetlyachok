"""Светлячок — персонаж, которым управляет игрок."""

import pygame

from game.settings import GRAVITY, JUMP_SPEED, MOVE_SPEED, WIDTH


class Player:
    """Светлячок, которым управляет игрок.

    Args:
        x: Левый край светлячка.
        y: Верхний край светлячка.
    """

    SIZE = 30

    def __init__(self, x: float, y: float) -> None:
        self.x = float(x)
        self.y = float(y)
        self.vy = 0.0
        self.prev_bottom = self.y + self.SIZE

    @property
    def rect(self) -> pygame.Rect:
        """Прямоугольник светлячка для столкновений и отрисовки."""
        return pygame.Rect(round(self.x), round(self.y), self.SIZE, self.SIZE)

    def move(self, direction: int, dt: float) -> None:
        """Сдвинуть по горизонтали: -1 влево, 1 вправо, 0 стоять.

        Если светлячок ушёл за край экрана, он появляется с другой стороны.
        """
        self.x += direction * MOVE_SPEED * dt
        if self.x > WIDTH:
            self.x = -self.SIZE
        elif self.x < -self.SIZE:
            self.x = WIDTH

    def fall(self, dt: float) -> None:
        """Применить гравитацию на один кадр."""
        self.prev_bottom = self.y + self.SIZE
        self.vy += GRAVITY * dt
        self.y += self.vy * dt

    def jump(self) -> None:
        """Оттолкнуться вверх."""
        self.vy = JUMP_SPEED
