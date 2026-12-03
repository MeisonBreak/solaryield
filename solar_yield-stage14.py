# === Stage 14: Избранное ===
# Project: SolarYield
import datetime


class Panel:
    def __init__(self, name, power_kw, tilt_deg, install_date):
        self.name = name
        self.power_kw = power_kw
        self.tilt_deg = tilt_deg
        self.install_date = install_date

    def is_favorite(self):
        return self._favorite

    def set_favorite(self, value=True):
        self._favorite = bool(value)

    def __repr__(self):
        return f"Panel(name={self.name!r}, power_kw={self.power_kw}, tilt_deg={self.tilt_deg}, install_date={self.install_date}, favorite={self._favorite})"


FAVORITES = []


def add_favorite(panel):
    if panel not in FAVORITES:
        FAVORITES.append(panel)


def remove_favorite(panel):
    if panel in FAVORITES:
        FAVORITES.remove(panel)


def is_favorite(panel):
    return panel in FAVORITES


def get_favorites():
    return list(FAVORITES)


def toggle_favorite(panel):
    if is_favorite(panel):
        remove_favorite(panel)
    else:
        add_favorite(panel)


def favorite_count():
    return len(FAVORITES)


def list_favorites():
    names = [p.name for p in FAVORITES]
    print("Избранные панели:")
    if not names:
        print("  (пусто)")
    else:
        for i, name in enumerate(names, start=1):
            print(f"  {i}. {name}")
    return names


def mark_favorite(panel):
    if panel in FAVORITES:
        print(f"'{panel.name}' уже в избранном.")
    else:
        add_favorite(panel)
        print(f"'{panel.name}' добавлен в избранное.")


def unmark_favorite(panel):
    if panel not in FAVORITES:
        print(f"'{panel.name}' не в избранном.")
    else:
        remove_favorite(panel)
        print(f"'{panel.name}' удалён из избранного.")


if __name__ == "__main__":
    panel1 = Panel("Панель Север", 400, 30, datetime.date(2022, 5, 12))
    panel2 = Panel("Панель Запад", 350, 25, datetime.date(2021, 8, 3))

    mark_favorite(panel1)
    toggle_favorite(panel2)
    toggle_favorite(panel2)
    list_favorites()
    print(f"Количество избранных: {favorite_count()}")
    unmark_favorite(panel1)
    list_favorites()
