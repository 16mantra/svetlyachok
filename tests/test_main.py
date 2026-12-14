"""Тесты аргументов командной строки и управления."""

import contextlib
import io
import unittest

import pygame

from game.app import read_direction
from main import parse_args


class TestArgs(unittest.TestCase):
    def assertRejected(self, argv):
        """Аргументы с ошибкой: argparse печатает её и завершает программу."""
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            parse_args(argv)

    def test_defaults(self):
        args = parse_args([])
        self.assertEqual(args.difficulty, "normal")
        self.assertEqual(args.attempts, 3)
        self.assertEqual(args.speed, 1.0)

    def test_custom(self):
        args = parse_args(["--player", "Alex", "--difficulty", "hard", "--attempts", "5"])
        self.assertEqual(args.player, "Alex")
        self.assertEqual(args.difficulty, "hard")
        self.assertEqual(args.attempts, 5)

    def test_bad_speed(self):
        self.assertRejected(["--speed", "10"])

    def test_bad_attempts(self):
        self.assertRejected(["--attempts", "0"])

    def test_bad_difficulty(self):
        self.assertRejected(["--difficulty", "ultra"])


class TestControls(unittest.TestCase):
    def keys(self, *pressed):
        state = {key: False for key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d)}
        state.update({key: True for key in pressed})
        return state

    def test_no_keys(self):
        self.assertEqual(read_direction(self.keys()), 0)

    def test_right(self):
        self.assertEqual(read_direction(self.keys(pygame.K_d)), 1)

    def test_left(self):
        self.assertEqual(read_direction(self.keys(pygame.K_LEFT)), -1)

    def test_both_cancel(self):
        self.assertEqual(read_direction(self.keys(pygame.K_LEFT, pygame.K_RIGHT)), 0)


if __name__ == "__main__":
    unittest.main()
