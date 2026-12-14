"""Настройки игры: размеры окна, физика, цвета и уровни сложности."""

WIDTH = 480
HEIGHT = 640
FPS = 60

GRAVITY = 1500          # ускорение падения, пикселей в секунду за секунду
JUMP_SPEED = -750       # скорость прыжка вверх
MOVE_SPEED = 350        # скорость движения влево-вправо

SKY_TOP_COLOR = (8, 10, 32)         # небо вверху экрана
SKY_BOTTOM_COLOR = (38, 30, 72)     # небо у горизонта
STAR_COLOR = (230, 230, 255)
PLAYER_COLOR = (214, 255, 102)      # светящееся брюшко светлячка
BODY_COLOR = (52, 40, 34)
WING_COLOR = (200, 220, 255)
GLOW_COLOR = (190, 255, 90)
LEAF_COLOR = (62, 150, 78)
LEAF_LIGHT_COLOR = (110, 196, 104)
LEAF_DARK_COLOR = (34, 96, 52)
TEXT_COLOR = (236, 240, 214)
ACCENT_COLOR = (214, 255, 102)
PANEL_COLOR = (28, 24, 64, 210)      # полупрозрачная подложка под текст

DRY_LEAF_COLOR = (150, 112, 60)     # сухой лист
DRY_LEAF_LIGHT_COLOR = (192, 150, 86)
DRY_LEAF_DARK_COLOR = (96, 68, 36)
DROP_COLOR = (150, 220, 255)        # капля росы

LEAF_HEIGHT = 12
STAR_COUNT = 70

LEAF_SPEED = (50, 110)  # скорость качающегося листа, пикселей в секунду (от и до)
DROP_SIZE = 14
DROP_POINTS = 25        # очков за каплю росы
DROP_CHANCE = 0.25      # вероятность капли над новым листом

# Параметры уровней сложности: расстояние между листьями, их ширина
# и доли качающихся (moving) и сухих (dry) листьев.
DIFFICULTIES = {
    "easy": {"min_gap": 60, "max_gap": 100, "leaf_width": 90, "moving": 0.1, "dry": 0.0},
    "normal": {"min_gap": 70, "max_gap": 130, "leaf_width": 70, "moving": 0.2, "dry": 0.1},
    "hard": {"min_gap": 90, "max_gap": 160, "leaf_width": 55, "moving": 0.3, "dry": 0.2},
}
