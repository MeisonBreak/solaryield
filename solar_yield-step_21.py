# === Stage 21: Текстовая гистограмма ===
# Project: SolarYield
from collections import Counter


def build_angle_histogram(angles):
    """Формирует текстовую гистограмму по значению угла наклона.

    angles - список чисел (градусы), например [15, 30, 45].
    Возвращает строку из блоков '█', где высота столбца пропорциональна
    количеству панелей с соответствующим углом. Порядок столбцов -
    по возрастанию угла.
    """
    if not angles:
        return "Углы наклона не указаны"

    buckets = Counter(angles)
    width = max(buckets.values())

    labels = " ".join(f"{angle}°" for angle in sorted(buckets))
    bars = "".join("█" * count for count in buckets.values())

    return f"{labels}\n{bars}  ({width})"


def pretty_print_angle_histogram(angles):
    """Выводит гистограмму угла наклона в консоль."""
    print(build_angle_histogram(angles))
