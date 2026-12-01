# === Stage 13: Слияние записей ===
# Project: SolarYield
from datetime import date


def choose_winner(field, a, b):
    if a is None:
        return b
    if b is None:
        return a
    if isinstance(a, date) and isinstance(b, date):
        return max(a, b)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return max(a, b)
    return a


def merge_panels(panel_a, panel_b):
    merged = {}
    for key in ('название', 'мощность', 'угол наклона', 'дата монтажа'):
        merged[key] = choose_winner(key, panel_a.get(key), panel_b.get(key))
    return merged


def merge_panels_by_date(panel_a, panel_b):
    winner = merge_panels(panel_a, panel_b)
    winner['дата монтажа'] = choose_winner('дата монтажа', panel_a.get('дата монтажа'), panel_b.get('дата монтажа'))
    return winner


if __name__ == '__main__':
    panel_a = {'название': 'Панель А', 'мощность': 400, 'угол наклона': 30, 'дата монтажа': date(2023, 1, 15)}
    panel_b = {'название': 'Панель B', 'мощность': 500, 'угол наклона': 35, 'дата монтажа': date(2022, 6, 20)}
    merged = merge_panels(panel_a, panel_b)
    print(merged)
