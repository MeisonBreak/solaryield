# === Stage 18: Общая сводка ===
# Project: SolarYield
from collections import Counter
from datetime import datetime


def summarize_panels(panels):
    """Сводка по всем панелям: количество, мощность и свежие записи.

    panels: итерируемый объект с объектами, у которых есть атрибуты
    name, power_kw, tilt_degrees, installed_on.
    Возвращает словарь со сводочными данными.
    """
    count = len(panels)
    power_distribution = Counter(p.power_kw for p in panels)
    power_distribution = dict(sorted(power_distribution.items()))

    fresh_records = []
    for p in panels:
        records = getattr(p, "readings", None)
        if not records:
            continue
        latest = max(records, key=lambda r: r.timestamp)
        fresh_records.append(
            {
                "name": p.name,
                "power_kw": p.power_kw,
                "timestamp": latest.timestamp,
                "value": latest.value,
            }
        )

    fresh_records.sort(key=lambda r: r["timestamp"], reverse=True)

    return {
        "total_panels": count,
        "power_distribution": power_distribution,
        "fresh_records": fresh_records,
    }


if __name__ == "__main__":
    class Reading:
        def __init__(self, value, timestamp):
            self.value = value
            self.timestamp = timestamp

    class Panel:
        def __init__(self, name, power_kw, tilt_degrees, installed_on, readings):
            self.name = name
            self.power_kw = power_kw
            self.tilt_degrees = tilt_degrees
            self.installed_on = installed_on
            self.readings = readings

    sample = [
        Panel(
            "Северная-1",
            400,
            30,
            datetime(2024, 1, 15),
            [Reading(12.5, datetime(2024, 6, 1)), Reading(13.1, datetime(2024, 6, 2))],
        ),
        Panel(
            "Восточная-1",
            350,
            25,
            datetime(2024, 2, 10),
            [Reading(11.8, datetime(2024, 6, 5))],
        ),
        Panel(
            "Западная-1",
            400,
            30,
            datetime(2024, 1, 15),
            [Reading(12.9, datetime(2024, 6, 3))],
        ),
    ]

    summary = summarize_panels(sample)
    print(f"Всего панелей: {summary['total_panels']}")
    print("Распределение по мощности:")
    for power, quantity in summary["power_distribution"].items():
        print(f"  {power} Вт: {quantity}")
    print("Самые свежие записи:")
    for record in summary["fresh_records"]:
        print(
            f"  {record['name']}: {record['value']} кВт*ч "
            f"(дата: {record['timestamp'].date()})"
        )
