"""Игра «Светлячок»: прыгай по листьям как можно выше.

Светлячок сам подпрыгивает, когда приземляется на лист.
Игрок двигает его влево и вправо. Упал вниз — потратил попытку.
Капли росы дают дополнительные очки, сухие листья ломаются после прыжка,
а некоторые листья качаются из стороны в сторону.
"""

import random
from datetime import datetime

from game.mechanics import LeafField, camera_shift, find_landing
from game.player import Player
from game.settings import DIFFICULTIES, DROP_POINTS, HEIGHT


class Game:
    """Состояние и логика одной игры.

    Args:
        player_name: Имя игрока.
        difficulty: ``easy``, ``normal`` или ``hard``.
        speed: Множитель скорости игры.
        attempts: Количество попыток.
        seed: Зерно случайных чисел (для одинаковых уровней).
    """

    def __init__(self, player_name: str = "Игрок", difficulty: str = "normal",
                 speed: float = 1.0, attempts: int = 3, seed=None) -> None:
        if difficulty not in DIFFICULTIES:
            raise ValueError(f"Неизвестная сложность: {difficulty}")
        self.player_name = player_name
        self.difficulty = difficulty
        self.settings = DIFFICULTIES[difficulty]
        self.speed = speed
        self.attempts = attempts
        self.random = random.Random(seed)
        self.attempts_left = attempts
        self.score = 0
        self.best_height = 0
        self.drops_collected = 0
        self.started_at = datetime.now()
        self.game_over = False
        self.new_round()

    @property
    def leaves(self) -> list:
        """Листья на экране."""
        return self.field.leaves

    @property
    def drops(self) -> list:
        """Капли росы на экране."""
        return self.field.drops

    def new_round(self) -> None:
        """Начать попытку: стартовый лист внизу и светлячок на нём."""
        self.round_height = 0
        self.field = LeafField(self.settings, self.random)
        start = self.field.start
        self.player = Player(start.centerx - Player.SIZE / 2, start.top - Player.SIZE)

    def update(self, dt: float, direction: int) -> None:
        """Обновить игру на один кадр.

        Args:
            dt: Время кадра в секундах.
            direction: Куда двигается игрок (-1, 0, 1).
        """
        if self.game_over:
            return
        dt *= self.speed
        player = self.player
        player.move(direction, dt)
        player.fall(dt)
        self.field.update(dt)

        leaf = find_landing(player, self.leaves)
        if leaf is not None:
            player.y = leaf.top - Player.SIZE
            player.jump()
            if leaf.kind == "dry":
                self.field.break_leaf(leaf)

        collected = self.field.collect_drops(player.rect)
        self.drops_collected += collected
        self.score += collected * DROP_POINTS

        shift = camera_shift(player)
        if shift:
            player.y += shift
            self.field.shift(shift)
            self.add_height(shift)

        self.field.fill()

        if player.y > HEIGHT:
            self.lose_attempt()

    def add_height(self, shift: float) -> None:
        """Засчитать подъём: одно очко за каждые 10 пикселей высоты."""
        before = int(self.round_height // 10)
        self.round_height += shift
        self.score += int(self.round_height // 10) - before

    def lose_attempt(self) -> None:
        """Светлячок упал: тратим попытку или заканчиваем игру."""
        self.best_height = max(self.best_height, int(self.round_height // 10))
        self.attempts_left -= 1
        if self.attempts_left > 0:
            self.new_round()
        else:
            self.game_over = True

    def result(self) -> dict:
        """Результат игры для сохранения в JSON."""
        return {
            "player": self.player_name,
            "date": self.started_at.strftime("%Y-%m-%d %H:%M:%S"),
            "difficulty": self.difficulty,
            "speed": self.speed,
            "attempts": self.attempts,
            "attempts_used": self.attempts - self.attempts_left,
            "score": self.score,
            "best_height_m": max(self.best_height, int(self.round_height // 10)),
            "drops": self.drops_collected,
        }
