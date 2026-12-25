# === Stage 23: Окупаемость ===
# Project: SolarYield
from __future__ import annotations


def calculate_payback_period(
    panel_name: str,
    power_kw: float,
    installed_capacity_kw: float,
    tariff_per_kwh: float,
    annual_generation_kwh: float,
    installation_cost: float,
    *,
    loss_factor: float = 0.10,
) -> dict[str, float | None]:
    effective_generation = annual_generation_kwh * (1 - loss_factor)
    annual_revenue = effective_generation * tariff_per_kwh
    if annual_revenue <= 0:
        return {
            "panel_name": panel_name,
            "annual_generation_kwh": annual_generation_kwh,
            "loss_factor": loss_factor,
            "effective_generation_kwh": 0.0,
            "annual_revenue": 0.0,
            "installation_cost": installation_cost,
            "payback_years": None,
        }
    payback_years = installation_cost / annual_revenue
    return {
        "panel_name": panel_name,
        "power_kw": power_kw,
        "installed_capacity_kw": installed_capacity_kw,
        "tariff_per_kwh": tariff_per_kwh,
        "annual_generation_kwh": annual_generation_kwh,
        "loss_factor": loss_factor,
        "effective_generation_kwh": effective_generation,
        "annual_revenue": annual_revenue,
        "installation_cost": installation_cost,
        "payback_years": payback_years,
    }


def format_payback_report(result: dict) -> str:
    lines = [f"Панель: {result['panel_name']}"]
    lines.append(f"Установленная мощность: {result['installed_capacity_kw']} кВт")
    lines.append(
        f"Тариф: {result['tariff_per_kwh']} руб/кВт·ч"
    )
    lines.append(f"Выработка в год: {result['annual_generation_kwh']} кВт·ч")
    lines.append(
        f"Коэффициент потерь: {result['loss_factor']:.0%}"
    )
    lines.append(
        f"Эффективная выработка: {result['effective_generation_kwh']:.1f} кВт·ч"
    )
    lines.append(
        f"Годовой доход: {result['annual_revenue']:.2f} руб"
    )
    lines.append(f"Стоимость установки: {result['installation_cost']:.2f} руб")
    if result["payback_years"] is None:
        lines.append("Срок окупаемости: не рассчитан")
    else:
        lines.append(
            f"Срок окупаемости: {result['payback_years']:.1f} лет"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    panel = "Южная-1"
    report = calculate_payback_period(
        panel_name=panel,
        power_kw=4.0,
        installed_capacity_kw=4.0,
        tariff_per_kwh=5.5,
        annual_generation_kwh=6200,
        installation_cost=480000,
        loss_factor=0.12,
    )
    print(format_payback_report(report))
