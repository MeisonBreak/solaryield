# === Stage 20: Топ записей ===
# Project: SolarYield
from collections import Counter


def top_panels_by_field(panels, field, limit=5):
    """
    Возвращает список панелей с наибольшим значением выбранного поля.

    panels - итерируемый объект, содержащий объекты «панель».
    field   - имя атрибута для сравнения.
    limit   - сколько первых записей вернуть.
    """
    if not panels:
        return []

    def sort_key(panel):
        value = getattr(panel, field, None)
        return (value is None, value)

    ranked = sorted(panels, key=sort_key, reverse=True)
    return ranked[:limit]


def top_panel_by_field(panels, field):
    """Возвращает единственную панель с максимальным значением поля."""
    return top_panels_by_field(panels, field, limit=1)


def panel_field_distribution(panels, field):
    """Статистика значений поля по панелям в виде списка кортежей."""
    values = [getattr(panel, field, None) for panel in panels]
    counts = Counter(value for value in values if value is not None)
    return counts.most_common()


def leading_panel_by_field(panels, field):
    """Панель с максимальным значением поля и её метрика."""
    best = top_panel_by_field(panels, field)
    if not best:
        return None
    return (best, getattr(best, field))


if __name__ == "__main__":
    class Panel:
        def __init__(self, name, power, tilt, install_date):
            self.name = name
            self.power = power
            self.tilt = tilt
            self.install_date = install_date

    sample = [
        Panel("Север", 400, 30, "2023-01-15"),
        Panel("Восток", 550, 15, "2022-06-20"),
        Panel("Запад", 300, 45, "2024-03-10"),
        Panel("Юг", 600, 20, "2021-11-05"),
        Panel("Центр", 450, 25, "2023-08-30"),
    ]

    most_power = top_panel_by_field(sample, "power")
    print("Самая мощная панель:", most_power.name, most_power.power, "Вт")

    most_tilt = top_panel_by_field(sample, "tilt", limit=3)
    print("Три панели с максимальным наклоном:", [p.name for p in most_tilt])

    distribution = panel_field_distribution(sample, "power")
    print("Распределение мощности:", distribution)

    leader = leading_panel_by_field(sample, "tilt")
    print("Лидер по наклону:", leader[0].name, leader[1], "градусов")
