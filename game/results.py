"""Сохранение и чтение результатов игр в JSON."""

import json
import os


def load_results(path: str) -> list:
    """Прочитать список результатов. Если файла нет или он испорчен — пустой список."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as file:
            results = json.load(file)
    except json.JSONDecodeError:
        return []
    return results if isinstance(results, list) else []


def save_result(result: dict, path: str) -> None:
    """Дописать результат в JSON-файл (список результатов)."""
    results = load_results(path)
    results.append(result)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=2)


def best_score(path: str, player: str) -> int:
    """Лучший результат игрока из сохранённых игр (0, если он ещё не играл)."""
    scores = [result.get("score", 0) for result in load_results(path)
              if result.get("player") == player]
    return max(scores, default=0)
