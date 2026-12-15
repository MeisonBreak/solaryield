# === Stage 19: Скользящее среднее ===
# Project: SolarYield
import statistics
from collections import deque


def rolling_mean(values, window):
    """Вычисляет скользящее среднее по числовому показателю.

    Окно — положительное целое число, не превышающее длину последовательности.
    """
    if window <= 0:
        raise ValueError("Длина окна должна быть положительной")
    if window > len(values):
        raise ValueError("Длина окна не может превышать длину данных")

    window = deque()
    result = []
    for value in values:
        window.append(value)
        if len(window) > window:
            window.popleft()
        result.append(statistics.fmean(window))
    return result


def rolling_min(values, window):
    """Минимальное значение на каждом шаге скользящего окна."""
    window = deque()
    result = []
    for value in values:
        window.append(value)
        if len(window) > window:
            window.popleft()
        result.append(min(window))
    return result


def rolling_max(values, window):
    """Максимальное значение на каждом шаге скользящего окна."""
    window = deque()
    result = []
    for value in values:
        window.append(value)
        if len(window) > window:
            window.popleft()
        result.append(max(window))
    return result
