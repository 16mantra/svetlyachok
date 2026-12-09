"""Настройки игры: размеры окна, физика, цвета и уровни сложности."""

WIDTH = 480
HEIGHT = 640
FPS = 60

GRAVITY = 1500          # ускорение падения, пикселей в секунду за секунду
JUMP_SPEED = -750       # скорость прыжка вверх
MOVE_SPEED = 350        # скорость движения влево-вправо

BG_COLOR = (15, 12, 40)
PLAYER_COLOR = (214, 255, 102)
GLOW_COLOR = (60, 70, 20)
LEAF_COLOR = (70, 168, 84)
TEXT_COLOR = (236, 240, 214)

LEAF_HEIGHT = 12

# Параметры уровней сложности: расстояние между листьями и их ширина.
DIFFICULTIES = {
    "easy": {"min_gap": 60, "max_gap": 100, "leaf_width": 90},
    "normal": {"min_gap": 70, "max_gap": 130, "leaf_width": 70},
    "hard": {"min_gap": 90, "max_gap": 160, "leaf_width": 55},
}
