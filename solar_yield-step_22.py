# === Stage 22: Сравнение периодов ===
# Project: SolarYield
from __future__ import annotations


class Period:
    """Один временной период с набором ключевых показателей."""

    def __init__(self, name: str, date_start: str, date_end: str,
                 generated_kwh: float, consumed_kwh: float,
                 losses_kwh: float, investment: float):
        self.name = name
        self.date_start = date_start
        self.date_end = date_end
        self.generated_kwh = generated_kwh
        self.consumed_kwh = consumed_kwh
        self.losses_kwh = losses_kwh
        self.investment = investment

    @property
    def duration_days(self) -> int:
        from datetime import date
        return abs((date.fromisoformat(self.date_end) -
                    date.fromisoformat(self.date_start)).days)

    @property
    def average_daily_yield(self) -> float:
        if self.duration_days == 0:
            return 0.0
        return self.generated_kwh / self.duration_days

    @property
    def efficiency(self) -> float:
        if self.generated_kwh == 0:
            return 0.0
        return self.consumed_kwh / self.generated_kwh * 100.0


def compare_periods(first: Period, second: Period) -> dict:
    """Сравнивает два периода по ключевым показателям."""
    return {
        "first": first.name,
        "second": second.name,
        "generated_delta": second.generated_kwh - first.generated_kwh,
        "generated_change_pct": (
            second.generated_kwh / first.generated_kwh - 1) * 100.0 if first.generated_kwh else 0.0,
        "consumed_delta": second.consumed_kwh - first.consumed_kwh,
        "consumed_change_pct": (
            second.consumed_kwh / first.consumed_kwh - 1) * 100.0 if first.consumed_kwh else 0.0,
        "losses_delta": second.losses_kwh - first.losses_kwh,
        "efficiency_delta": second.efficiency - first.efficiency,
        "average_daily_delta": (
            second.average_daily_yield - first.average_daily_yield),
        "winner": first.name if first.average_daily_yield >= second.average_daily_yield else second.name,
    }


def best_period(first: Period, second: Period) -> Period:
    """Возвращает период с более высокой средней суточной выработкой."""
    return first if first.average_daily_yield >= second.average_daily_yield else second
