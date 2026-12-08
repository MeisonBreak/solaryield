# === Stage 16: Смена статуса ===
# Project: SolarYield
from datetime import date


STATUS_INSTALLED = "установлена"
STATUS_DECOMMISSIONED = "смонтирована"
STATUS_REMOVED = "изъята"


class SolarPanel:
    def __init__(self, name, power, tilt, install_date):
        self.name = name
        self.power = power
        self.tilt = tilt
        self.install_date = install_date
        self.status = STATUS_INSTALLED

    def change_status(self, new_status, reason):
        allowed = {
            STATUS_INSTALLED: [STATUS_DECOMMISSIONED, STATUS_REMOVED],
            STATUS_DECOMMISSIONED: [STATUS_REMOVED],
            STATUS_REMOVED: [],
        }
        if new_status not in allowed.get(self.status, []):
            raise ValueError(
                f"Недопустимый переход статуса: {self.status} -> {new_status}"
            )
        self.status = new_status
        self.status_change_reason = reason

    def __repr__(self):
        return (
            f"SolarPanel(name={self.name!r}, power={self.power}, "
            f"tilt={self.tilt}, install_date={self.install_date}, "
            f"status={self.status!r}, reason={self.status_change_reason!r})"
        )


if __name__ == "__main__":
    panel = SolarPanel("P-001", 400, 30, date(2023, 5, 15))
    panel.change_status(STATUS_DECOMMISSIONED, "дефект инвертора")
    print(panel)
    panel.change_status(STATUS_REMOVED, "демоунтаж")
    print(panel)
    try:
        panel.change_status(STATUS_INSTALLED, "повторный монтаж")
    except ValueError as exc:
        print(exc)
