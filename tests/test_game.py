"""Тесты игрового процесса."""

import unittest

import pygame

from game.game import Game
from game.player import Player
from game.settings import DROP_POINTS, HEIGHT


class TestGame(unittest.TestCase):
    def setUp(self):
        self.game = Game("Тест", "normal", attempts=2, seed=1)

    def test_wrong_difficulty(self):
        with self.assertRaises(ValueError):
            Game(difficulty="ultra")

    def test_player_starts_on_leaf(self):
        start = self.game.leaves[0]
        self.assertEqual(self.game.player.rect.bottom, start.top)

    def test_bounce_from_start_leaf(self):
        for _ in range(5):
            self.game.update(1 / 60, 0)
        self.assertLess(self.game.player.vy, 0)

    def test_climbing_gives_score(self):
        self.game.player.y = 50
        self.game.update(1 / 60, 0)
        self.assertGreater(self.game.score, 0)

    def test_add_height_counts_every_ten_pixels(self):
        self.game.add_height(25)
        self.game.add_height(5)
        self.assertEqual(self.game.score, 3)

    def test_speed_changes_movement(self):
        fast = Game(speed=2.0, seed=1)
        slow = Game(speed=0.5, seed=1)
        fast.update(1 / 60, 1)
        slow.update(1 / 60, 1)
        self.assertGreater(fast.player.x, slow.player.x)

    def land_on(self, leaf):
        """Поставить светлячка чуть выше листа, падающим вниз."""
        player = self.game.player
        player.x = leaf.centerx - Player.SIZE / 2
        player.y = leaf.top - Player.SIZE - 2
        player.vy = 200

    def test_dry_leaf_breaks(self):
        leaf = self.game.leaves[1]
        leaf.kind = "dry"
        self.land_on(leaf)
        self.game.update(1 / 60, 0)
        self.assertNotIn(leaf, self.game.leaves)
        self.assertLess(self.game.player.vy, 0)

    def test_drop_gives_points(self):
        self.game.field.drops = [pygame.Rect(self.game.player.rect.center, (14, 14))]
        self.game.update(1 / 60, 0)
        self.assertEqual(self.game.drops_collected, 1)
        self.assertGreaterEqual(self.game.score, DROP_POINTS)
        self.assertEqual(self.game.result()["drops"], 1)

    def test_fall_costs_attempt(self):
        self.game.player.y = HEIGHT + 10
        self.game.update(1 / 60, 0)
        self.assertEqual(self.game.attempts_left, 1)
        self.assertFalse(self.game.game_over)

    def test_game_over(self):
        for _ in range(2):
            self.game.player.y = HEIGHT + 10
            self.game.update(1 / 60, 0)
        self.assertTrue(self.game.game_over)
        self.assertEqual(self.game.result()["attempts_used"], 2)

    def test_no_update_after_game_over(self):
        self.game.game_over = True
        y = self.game.player.y
        self.game.update(1 / 60, 1)
        self.assertEqual(self.game.player.y, y)

    def test_result_fields(self):
        result = self.game.result()
        self.assertEqual(result["player"], "Тест")
        self.assertEqual(result["difficulty"], "normal")
        for key in ("date", "score", "attempts", "best_height_m"):
            self.assertIn(key, result)


if __name__ == "__main__":
    unittest.main()
