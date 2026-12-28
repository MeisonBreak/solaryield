# === Stage 24: Ключевые метрики ===
# Project: SolarYield
from dataclasses import dataclass, field
from datetime import date


@dataclass
class ProjectMetrics:
    """Ключевые метрики окупаемости солнечной системы."""

    installed_power_kw: float
    tilt_deg: float
    installation_date: date
    electricity_price_per_kwh: float
    system_cost_rub: float
    orientation: str = "юг"
    monthly_losses_pct: float = 12.0
    annual_irradiances_kwh_m2: dict = field(default_factory=dict)

    def _effective_area(self) -> float:
        import math

        tilt_factor = max(0.0, math.cos(math.radians(self.tilt_deg)))
        return 1.0 * tilt_factor

    def _monthly_generation_kwh(self, month: str) -> float:
        irradiance = self.annual_irradiances_kwh_m2.get(month, 0.0)
        if irradiance <= 0.0:
            return 0.0
        efficiency = self.installed_power_kw / 1.0
        usable = efficiency * irradiance
        losses = 1.0 - self.monthly_losses_pct / 100.0
        return usable * losses

    def monthly_generation(self) -> dict:
        months = [
            "янв",
            "фев",
            "мар",
            "апр",
            "мая",
            "июн",
            "июл",
            "авг",
            "сен",
            "окт",
            "ноя",
            "дек",
        ]
        return {m: self._monthly_generation_kwh(m) for m in months}

    def annual_generation_kwh(self) -> float:
        return sum(self.monthly_generation().values())

    def annual_generation_mwh(self) -> float:
        return self.annual_generation_kwh() / 1000.0

    def annual_savings_rub(self) -> float:
        return self.annual_generation_kwh() * self.electricity_price_per_kwh

    def payback_years(self) -> float:
        if self.annual_savings_rub() <= 0.0:
            return float("inf")
        return self.system_cost_rub / self.annual_savings_rub()

    def co2_avoided_tons(self) -> float:
        return self.annual_generation_kwh() / 1000.0 * 0.4

    def report(self) -> str:
        lines = []
        lines.append("=" * 52)
        lines.append("  SolarYield — сводка по окупаемости")
        lines.append("=" * 52)
        lines.append(f"Ориентация панели : {self.orientation}")
        lines.append(f"Мощность (ном.)  : {self.installed_power_kw:.2f} кВт")
        lines.append(f"Угол наклона     : {self.tilt_deg:g}°")
        lines.append(f"Монтаж           : {self.installation_date}")
        lines.append("-" * 52)
        lines.append(f"Стоимость системы: {self.system_cost_rub:,.0f} ₽")
        lines.append(f"Тариф на эл.энергию: {self.electricity_price_per_kwh:.2f} ₽/кВт·ч")
        lines.append(f"Потери в месяц   : {self.monthly_losses_pct:.1f}%")
        lines.append("-" * 52)
        total = 0.0
        for month in self.monthly_generation():
            lines.append(f"  {month:<4} : {self.monthly_generation()[month]:7.1f} кВт·ч")
            total += self.monthly_generation()[month]
        lines.append("-" * 52)
        lines.append(f"Годовая выработка : {self.annual_generation_kwh():,.1f} кВт·ч")
        lines.append(f"Годовая экономия  : {self.annual_savings_rub():,.0f} ₽")
        lines.append(f"Окупаемость       : {self.payback_years():.1f} лет")
        lines.append(f"CO2 сэкономлено  : {self.co2_avoided_tons():.2f} т")
        lines.append("=" * 52)
        return "\n".join(lines)


def print_project_report(metrics: ProjectMetrics) -> None:
    print(metrics.report())
