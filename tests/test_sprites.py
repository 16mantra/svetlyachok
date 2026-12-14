"""Тесты картинок."""

import random
import unittest

from game.settings import HEIGHT, SKY_BOTTOM_COLOR, SKY_TOP_COLOR, WIDTH
from game.sprites import make_background, make_drop, make_leaf, make_stars, mix


class TestSprites(unittest.TestCase):
    def test_mix(self):
        self.assertEqual(mix((0, 0, 0), (100, 200, 50), 0.5), (50, 100, 25))

    def test_background_gradient(self):
        background = make_background()
        self.assertEqual(background.get_size(), (WIDTH, HEIGHT))
        self.assertEqual(tuple(background.get_at((0, 0)))[:3], SKY_TOP_COLOR)
        self.assertNotEqual(tuple(background.get_at((0, HEIGHT - 1)))[:3], SKY_TOP_COLOR)
        self.assertNotEqual(SKY_TOP_COLOR, SKY_BOTTOM_COLOR)

    def test_stars_inside_screen(self):
        for x, y, radius, brightness in make_stars(random.Random(1), 30):
            self.assertTrue(0 <= x <= WIDTH and 0 <= y <= HEIGHT)

    def test_leaf_wider_than_hitbox(self):
        self.assertGreater(make_leaf(70).get_width(), 70)

    def test_dry_leaf_other_color(self):
        green, dry = make_leaf(70), make_leaf(70, dry=True)
        self.assertNotEqual(green.get_at((38, 9)), dry.get_at((38, 9)))

    def test_drop_has_picture(self):
        drop = make_drop()
        self.assertGreater(drop.get_at((7, 13)).a, 0)


if __name__ == "__main__":
    unittest.main()
