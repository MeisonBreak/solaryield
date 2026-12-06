# === Stage 15: Статусы записей ===
# Project: SolarYield
from dataclasses import dataclass
from datetime import date
from enum import Enum


class PanelStatus(Enum):
    """Статусы жизненного цикла солнечной панели."""

    NEW = "new"
    IN_SERVICE = "in_service"
    DEGRADED = "degraded"
    REPLACED = "replaced"
    RETIRED = "retired"


def is_valid_transition(from_status, to_status):
    """Возвращает True, если переход между статусами допустим."""

    transitions = {
        PanelStatus.NEW: {PanelStatus.IN_SERVICE},
        PanelStatus.IN_SERVICE: {PanelStatus.IN_SERVICE, PanelStatus.DEGRADED, PanelStatus.RETIRED},
        PanelStatus.DEGRADED: {PanelStatus.DEGRADED, PanelStatus.IN_SERVICE, PanelStatus.RETIRED},
        PanelStatus.REPLACED: {PanelStatus.NEW},
        PanelStatus.RETIRED: set(),
    }
    return to_status in transitions.get(from_status, set())


@dataclass
class Panel:
    """Солнечная панель со статусом жизненного цикла."""

    name: str
    power_kw: float
    tilt_deg: float
    install_date: date
    status: PanelStatus = PanelStatus.NEW

    def change_status(self, new_status):
        """Меняет статус, если переход допустим."""

        if not is_valid_transition(self.status, new_status):
            raise ValueError(
                f"Недопустимый переход: {self.status.value} -> {new_status.value}"
            )
        self.status = new_status
