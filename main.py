"""Запуск игры: python main.py --player Alex --difficulty hard"""

import argparse

from game.app import run
from game.game import Game
from game.settings import DIFFICULTIES


def parse_args(argv=None) -> argparse.Namespace:
    """Разобрать аргументы командной строки."""
    parser = argparse.ArgumentParser(description="Светлячок — прыгай по листьям вверх.")
    parser.add_argument("--player", default="Игрок", help="имя игрока")
    parser.add_argument("--difficulty", default="normal", choices=DIFFICULTIES,
                        help="уровень сложности")
    parser.add_argument("--speed", type=float, default=1.0,
                        help="скорость игры от 0.5 до 2.0")
    parser.add_argument("--attempts", type=int, default=3,
                        help="количество попыток")
    parser.add_argument("--results", default="results/results.json",
                        help="файл для сохранения результатов")
    args = parser.parse_args(argv)
    if not 0.5 <= args.speed <= 2.0:
        parser.error("скорость должна быть от 0.5 до 2.0")
    if args.attempts < 1:
        parser.error("попыток должно быть хотя бы 1")
    return args


def main() -> None:
    """Точка входа."""
    args = parse_args()
    game = Game(args.player, args.difficulty, args.speed, args.attempts)
    run(game, args.results)


if __name__ == '__main__':
    main()
