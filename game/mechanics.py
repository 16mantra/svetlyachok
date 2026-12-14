"""Механики уровня: листья, капли росы, приземление и сдвиг камеры."""

import random

import pygame

from game.player import Player
from game.settings import (DROP_CHANCE, DROP_SIZE, HEIGHT, LEAF_HEIGHT, LEAF_SPEED,
                           WIDTH)


class Leaf(pygame.Rect):
    """Лист — прямоугольник с видом.

    Виды: ``normal`` — обычный, ``moving`` — качается влево-вправо,
    ``dry`` — сухой, ломается после одного прыжка.

    Args:
        x, y, width: Положение и ширина листа.
        kind: Вид листа.
        speed: Скорость качания (только для ``moving``).
    """

    def __init__(self, x: float, y: float, width: int, kind: str = "normal",
                 speed: float = 0) -> None:
        super().__init__(x, y, width, LEAF_HEIGHT)
        self.kind = kind
        self.speed = speed
        self.exact_x = float(x)     # Rect хранит целые числа, а двигаем плавно

    def update(self, dt: float) -> None:
        """Качающийся лист сдвигается и отскакивает от краёв экрана."""
        if self.kind != "moving":
            return
        self.exact_x += self.speed * dt
        if self.exact_x < 0 or self.exact_x > WIDTH - self.width:
            self.speed = -self.speed
            self.exact_x = min(max(self.exact_x, 0), WIDTH - self.width)
        self.x = round(self.exact_x)


class LeafField:
    """Листья и капли росы на экране: создаёт новые сверху и убирает ушедшие вниз.

    Args:
        settings: Параметры сложности из ``DIFFICULTIES``.
        rng: Генератор случайных чисел.
    """

    def __init__(self, settings: dict, rng: random.Random) -> None:
        self.settings = settings
        self.rng = rng
        self.leaves = [Leaf(WIDTH // 2 - 60, HEIGHT - 40, 120)]
        self.drops = []
        self.fill()

    @property
    def start(self) -> Leaf:
        """Самый нижний лист, с него начинается попытка."""
        return self.leaves[0]

    def choose_kind(self) -> str:
        """Выбрать вид нового листа по долям из настроек сложности."""
        roll = self.rng.random()
        if roll < self.settings["dry"]:
            return "dry"
        if roll < self.settings["dry"] + self.settings["moving"]:
            return "moving"
        return "normal"

    def add_leaf(self) -> None:
        """Добавить лист выше самого верхнего, иногда с каплей росы над ним."""
        gap = self.rng.randint(self.settings["min_gap"], self.settings["max_gap"])
        width = self.settings["leaf_width"]
        x = self.rng.randint(0, WIDTH - width)
        y = self.leaves[-1].top - gap
        kind = self.choose_kind()
        speed = self.rng.choice((-1, 1)) * self.rng.randint(*LEAF_SPEED)
        self.leaves.append(Leaf(x, y, width, kind, speed if kind == "moving" else 0))
        if kind == "normal" and self.rng.random() < DROP_CHANCE:
            drop_x = x + width // 2 - DROP_SIZE // 2
            self.drops.append(pygame.Rect(drop_x, y - 45, DROP_SIZE, DROP_SIZE))

    def fill(self) -> None:
        """Убрать листья и капли ниже экрана и достроить новые листья до верха."""
        self.leaves = [leaf for leaf in self.leaves if leaf.top < HEIGHT]
        self.drops = [drop for drop in self.drops if drop.top < HEIGHT]
        while self.leaves[-1].top > 0:
            self.add_leaf()

    def update(self, dt: float) -> None:
        """Подвинуть качающиеся листья."""
        for leaf in self.leaves:
            leaf.update(dt)

    def shift(self, dy: float) -> None:
        """Сдвинуть все листья и капли вниз на ``dy`` пикселей."""
        for item in self.leaves + self.drops:
            item.y += dy

    def break_leaf(self, leaf: Leaf) -> None:
        """Убрать лист (сухой лист ломается после прыжка)."""
        if leaf is not self.leaves[-1]:     # верхний оставляем: от него строятся новые
            self.leaves.remove(leaf)

    def collect_drops(self, rect: pygame.Rect) -> int:
        """Убрать капли, которых коснулся светлячок, и вернуть их количество."""
        touched = [drop for drop in self.drops if drop.colliderect(rect)]
        for drop in touched:
            self.drops.remove(drop)
        return len(touched)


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
