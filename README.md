# Светлячок

Простая игра на pygame: светлячок прыгает по листьям вверх. Игрок двигает его влево и вправо, а за высоту начисляются очки. Если светлячок упал вниз, тратится попытка.

## Запуск

```bash
pip install -r requirements.txt
python main.py --player Alex --difficulty hard
```

Параметры: `--player`, `--difficulty` (easy/normal/hard), `--speed` (0.5–2.0), `--attempts`, `--results`.

Управление: стрелки или A/D, R — заново после проигрыша, Esc — выход.

Результаты сохраняются в `results/results.json`.

## Тесты

```bash
python -m unittest
```

## Документация

```bash
python -m sphinx -b html docs docs/_build/html
```

Готовая документация открывается из `docs/_build/html/index.html`.

## Файлы

- `main.py` — разбор аргументов и запуск
- `game/settings.py` — размеры окна, физика, цвета, уровни сложности
- `game/player.py` — класс `Player` (светлячок)
- `game/mechanics.py` — листья (`LeafField`), приземление, сдвиг камеры
- `game/game.py` — класс `Game`: очки, попытки, результат игры
- `game/renderer.py` — класс `Renderer`: отрисовка кадра
- `game/results.py` — сохранение результатов в JSON
- `game/app.py` — окно и игровой цикл
- `tests/` — тесты на каждый модуль
- `docs/` — документация Sphinx
