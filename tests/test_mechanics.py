"""Тесты листьев, приземления и камеры."""

import random
import unittest

import pygame

from game.mechanics import LeafField, camera_shift, find_landing
from game.player import Player
from game.settings import DIFFICULTIES, HEIGHT, WIDTH


class TestLeafField(unittest.TestCase):
    def setUp(self):
        self.field = LeafField(DIFFICULTIES["normal"], random.Random(1))

    def test_screen_filled_with_leaves(self):
        self.assertGreater(len(self.field.leaves), 3)
        self.assertLessEqual(self.field.leaves[-1].top, 0)

    def test_leaves_inside_screen_width(self):
        for leaf in self.field.leaves:
            self.assertGreaterEqual(leaf.left, 0)
            self.assertLessEqual(leaf.right, WIDTH)

    def test_gaps_follow_difficulty(self):
        settings = DIFFICULTIES["normal"]
        leaves = self.field.leaves
        for lower, upper in zip(leaves, leaves[1:]):
            gap = lower.top - upper.top
            self.assertTrue(settings["min_gap"] <= gap <= settings["max_gap"])

    def test_shift_and_fill_removes_low_leaves(self):
        self.field.shift(HEIGHT)
        self.field.fill()
        for leaf in self.field.leaves:
            self.assertLess(leaf.top, HEIGHT)
        self.assertLessEqual(self.field.leaves[-1].top, 0)


class TestLanding(unittest.TestCase):
    def setUp(self):
        self.leaf = pygame.Rect(100, 300, 70, 12)

    def falling_player(self, x):
        player = Player(x, 300 - Player.SIZE - 5)
        player.vy = 300
        player.fall(1 / 30)
        return player

    def test_lands_on_leaf(self):
        player = self.falling_player(110)
        self.assertIs(find_landing(player, [self.leaf]), self.leaf)

    def test_misses_leaf_aside(self):
        player = self.falling_player(300)
        self.assertIsNone(find_landing(player, [self.leaf]))

    def test_no_landing_while_flying_up(self):
        player = Player(110, 300 - Player.SIZE)
        player.vy = -100
        self.assertIsNone(find_landing(player, [self.leaf]))


class TestCamera(unittest.TestCase):
    def test_no_shift_low_on_screen(self):
        self.assertEqual(camera_shift(Player(100, HEIGHT - 100)), 0)

    def test_shift_when_high(self):
        self.assertAlmostEqual(camera_shift(Player(100, 50)), HEIGHT / 3 - 50)


if __name__ == "__main__":
    unittest.main()
