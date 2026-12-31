# === Stage 25: Взвешенный рейтинг ===
# Project: SolarYield
def weight_panel_score(panel, weights):
    """
    Возвращает взвешенную сумму показателей панели.
    
    weights: dict вида {'название': w, 'мощность': w, 'угол наклона': w, 'дата монтажа': w}
    """
    raw = {
        'название': panel['название'],
        'мощность': panel['мощность'],
        'угол наклона': panel['угол наклона'],
        'дата монтажа': panel['дата монтажа'],
    }
    return sum(weights.get(key, 0) * value for key, value in raw.items())


def normalize_values(values):
    """Нормализует список чисел к диапазону [0, 1]."""
    if not values:
        return values
    min_value = min(values)
    max_value = max(values)
    if max_value == min_value:
        return [0.0 for _ in values]
    return [(value - min_value) / (max_value - min_value) for value in values]


def rank_panels(panels, weights):
    """Ранжирует панели по взвешенной сумме показателей."""
    if not panels:
        return []
    scored = [(panel, weight_panel_score(panel, weights)) for panel in panels]
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored
