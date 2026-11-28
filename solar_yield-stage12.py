# === Stage 12: Быстрые фильтры ===
# Project: SolarYield
from datetime import date, timedelta


def _today_panel_records(records, today=None):
    if today is None:
        today = date.today()
    return [r for r in records if r["date"] == today]


def _this_week_panel_records(records, today=None):
    if today is None:
        today = date.today()
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)
    return [r for r in records if monday <= r["date"] <= sunday]


def _overdue_panel_records(records, today=None):
    if today is None:
        today = date.today()
    return [r for r in records if r["date"] < today]


def filter_panel_records(records, filter_name, today=None):
    if filter_name == "today":
        return _today_panel_records(records, today)
    if filter_name == "this_week":
        return _this_week_panel_records(records, today)
    if filter_name == "overdue":
        return _overdue_panel_records(records, today)
    return []


if __name__ == "__main__":
    sample = [
        {"name": "Северная", "power": 350, "angle": 30, "date": date(2025, 1, 1)},
        {"name": "Южная", "power": 400, "angle": 35, "date": date(2025, 1, 15)},
        {"name": "Западная", "power": 300, "angle": 45, "date": date(2025, 1, 20)},
    ]
    for name in ("today", "this_week", "overdue"):
        print(name, filter_panel_records(sample, name))
