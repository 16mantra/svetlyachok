"""Окно игры и игровой цикл."""

import pygame

from game.game import Game
from game.renderer import Renderer
from game.results import best_score, save_result
from game.settings import FPS, HEIGHT, WIDTH


def read_direction(keys) -> int:
    """Направление по нажатым клавишам: -1 влево, 1 вправо, 0 стоять."""
    right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
    left = keys[pygame.K_LEFT] or keys[pygame.K_a]
    return int(right) - int(left)


def run(game: Game, results_path: str) -> None:
    """Открыть окно и запустить игровой цикл."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Светлячок")
    clock = pygame.time.Clock()
    renderer = Renderer(screen)
    record = best_score(results_path, game.player_name)
    saved = False
    running = True

    while running:
        dt = clock.tick(FPS) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r and game.game_over:
                    game = Game(game.player_name, game.difficulty, game.speed, game.attempts)
                    record = best_score(results_path, game.player_name)
                    renderer.frame = 0
                    saved = False

        game.update(min(dt, 0.05), read_direction(pygame.key.get_pressed()))

        if game.game_over and not saved:
            save_result(game.result(), results_path)
            saved = True

        renderer.draw(game, record)
        pygame.display.flip()

    if not saved and game.score > 0:
        save_result(game.result(), results_path)
    pygame.quit()
