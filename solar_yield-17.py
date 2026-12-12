# === Stage 17: Просмотр истории ===
# Project: SolarYield
def format_panel_history(panel: dict) -> str:
    """Компактное представление истории одной записи «панель».

    Отображает ключевые атрибуты панели в едином строковом блоке,
    группируя их по смыслу и разделяя разделителем для удобства чтения.
    """
    separators = ["─" * 10, "─" * 10, "─" * 10]

    lines = []
    lines.append(f"Название: {panel.get('название', '—')}")
    lines.append(f"Мощность: {panel.get('мощность', '—')} Вт")
    lines.append(f"Угол наклона: {panel.get('угол_наклона', '—')}°")
    lines.append(f"Дата монтажа: {panel.get('дата_монтажа', '—')}")

    history = panel.get('история', [])
    if history:
        lines.append(f"Измерений: {len(history)}")
    else:
        lines.append("Измерений: 0")

    return "\n".join(lines)


if __name__ == "__main__":
    sample_panel = {
        "название": "Северная-01",
        "мощность": 350,
        "угол_наклона": 30,
        "дата_монтажа": "2024-03-15",
        "история": [
            {"показание": 1200, "дата": "2024-04-01"},
            {"показание": 1350, "дата": "2024-05-01"},
        ],
    }

    print(format_panel_history(sample_panel))
