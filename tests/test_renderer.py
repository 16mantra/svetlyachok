"""Тесты отрисовки."""

import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")   # окно не открывается

import pygame

from game.game import Game
from game.renderer import Renderer
from game.settings import HEIGHT, WIDTH


class TestRenderer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.screen = pygame.display.set_mode((WIDTH, HEIGHT))

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_leaf_sprites_cached(self):
        renderer = Renderer(self.screen)
        self.assertIs(renderer.leaf_sprite(70), renderer.leaf_sprite(70))
        self.assertIsNot(renderer.leaf_sprite(70), renderer.leaf_sprite(70, dry=True))

    def test_draw_all_screens(self):
        renderer = Renderer(self.screen)
        game = Game(seed=1)
        renderer.draw(game, record=10)
        game.game_over = True
        renderer.draw(game, record=10)
        self.assertEqual(renderer.frame, 2)


if __name__ == "__main__":
    unittest.main()
