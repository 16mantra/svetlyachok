"""Тесты светлячка."""

import unittest

from game.player import Player
from game.settings import GRAVITY, JUMP_SPEED, WIDTH


class TestPlayer(unittest.TestCase):
    def test_gravity(self):
        player = Player(100, 100)
        player.fall(0.1)
        self.assertAlmostEqual(player.vy, GRAVITY * 0.1)
        self.assertGreater(player.y, 100)

    def test_fall_remembers_previous_bottom(self):
        player = Player(100, 100)
        player.fall(0.1)
        self.assertEqual(player.prev_bottom, 100 + Player.SIZE)

    def test_jump(self):
        player = Player(100, 100)
        player.jump()
        self.assertEqual(player.vy, JUMP_SPEED)

    def test_move_right(self):
        player = Player(100, 100)
        player.move(1, 0.1)
        self.assertGreater(player.x, 100)

    def test_stand_still(self):
        player = Player(100, 100)
        player.move(0, 0.1)
        self.assertEqual(player.x, 100)

    def test_wrap_around_right_edge(self):
        player = Player(WIDTH - 1, 100)
        player.move(1, 0.1)
        self.assertLess(player.x, 0)

    def test_wrap_around_left_edge(self):
        player = Player(-Player.SIZE + 1, 100)
        player.move(-1, 0.1)
        self.assertEqual(player.x, WIDTH)

    def test_rect_size(self):
        rect = Player(10.4, 20.6).rect
        self.assertEqual((rect.x, rect.y, rect.width), (10, 21, Player.SIZE))


if __name__ == "__main__":
    unittest.main()
