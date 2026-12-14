"""Тесты листьев, приземления и камеры."""

import random
import unittest

import pygame

from game.mechanics import Leaf, LeafField, camera_shift, find_landing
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


class TestLeafKinds(unittest.TestCase):
    def test_normal_leaf_stays(self):
        leaf = Leaf(100, 200, 70)
        leaf.update(1)
        self.assertEqual(leaf.x, 100)

    def test_moving_leaf_moves(self):
        leaf = Leaf(100, 200, 70, "moving", speed=60)
        leaf.update(0.5)
        self.assertEqual(leaf.x, 130)

    def test_moving_leaf_bounces_off_edge(self):
        leaf = Leaf(WIDTH - 75, 200, 70, "moving", speed=60)
        leaf.update(1)
        self.assertEqual(leaf.right, WIDTH)
        self.assertLess(leaf.speed, 0)

    def test_kind_follows_settings(self):
        only_dry = dict(DIFFICULTIES["normal"], dry=1.0, moving=0.0)
        field = LeafField(only_dry, random.Random(1))
        self.assertTrue(all(leaf.kind == "dry" for leaf in field.leaves[1:]))
        self.assertEqual(field.start.kind, "normal")

    def test_break_leaf(self):
        field = LeafField(DIFFICULTIES["normal"], random.Random(1))
        leaf = field.leaves[1]
        field.break_leaf(leaf)
        self.assertNotIn(leaf, field.leaves)

    def test_collect_drops(self):
        field = LeafField(DIFFICULTIES["normal"], random.Random(1))
        field.drops = [pygame.Rect(100, 100, 14, 14), pygame.Rect(300, 300, 14, 14)]
        self.assertEqual(field.collect_drops(pygame.Rect(95, 95, 30, 30)), 1)
        self.assertEqual(len(field.drops), 1)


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
