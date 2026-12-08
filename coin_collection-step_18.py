# === Stage 18: Смена статуса ===
# Project: CoinCollection
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class CoinStatus(str, Enum):
    """Статус монеты в коллекции."""

    UNSEEN = "unseen"
    IN_HANDS = "in_hands"
    DISPLAY = "display"
    SELL = "sell"

    @classmethod
    def transitions(cls) -> dict[str, set[str]]:
        return {
            cls.UNSEEN: {cls.IN_HANDS},
            cls.IN_HANDS: {cls.DISPLAY, cls.SELL},
            cls.DISPLAY: {cls.SELL},
            cls.SELL: set(),
        }


@dataclass
class StatusChange:
    from_status: CoinStatus
    to_status: CoinStatus
    reason: str


@dataclass
class Coin:
    name: str
    country: str
    year: int
    condition: str
    status: CoinStatus = CoinStatus.UNSEEN
    history: list[StatusChange] = field(default_factory=list)

    def change_status(self, to_status: CoinStatus, reason: str) -> StatusChange:
        if to_status is None or not isinstance(to_status, CoinStatus):
            raise ValueError("Статус должен быть объектом CoinStatus")
        if to_status == self.status:
            raise ValueError(f"Монета '{self.name}' уже имеет статус {self.status.value}")
        allowed = CoinStatus.transitions().get(self.status, set())
        if to_status not in allowed:
            raise ValueError(
                f"Недопустимый переход для монеты '{self.name}': "
                f"{self.status.value} -> {to_status.value}"
            )
        change = StatusChange(self.status, to_status, reason)
        self.history.append(change)
        self.status = to_status
        return change


if __name__ == "__main__":
    coin = Coin("Rublev", "Russia", 1997, "uncirculated")
    print(coin.change_status(CoinStatus.IN_HANDS, "куплена на аукционе"))
    print(coin.change_status(CoinStatus.DISPLAY, "поставлена в витрину"))
    try:
        coin.change_status(CoinStatus.SELL, "хочу продать")
    except ValueError as exc:
        print(exc)
