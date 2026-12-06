# === Stage 17: Статусы записей ===
# Project: CoinCollection
from enum import Enum, auto


class CoinLifecycleStatus(Enum):
    CATALOGUED = auto()
    ACQUIRED = auto()
    VERIFIED = auto()
    LISTED = auto()
    EXCHANGED = auto()
    RETIRED = auto()


_TRANSITIONS = {
    CoinLifecycleStatus.CATALOGUED: {
        CoinLifecycleStatus.ACQUIRED,
        CoinLifecycleStatus.RETIRED,
    },
    CoinLifecycleStatus.ACQUIRED: {
        CoinLifecycleStatus.VERIFIED,
        CoinLifecycleStatus.EXCHANGED,
        CoinLifecycleStatus.RETIRED,
    },
    CoinLifecycleStatus.VERIFIED: {
        CoinLifecycleStatus.LISTED,
        CoinLifecycleStatus.EXCHANGED,
        CoinLifecycleStatus.RETIRED,
    },
    CoinLifecycleStatus.LISTED: {
        CoinLifecycleStatus.EXCHANGED,
        CoinLifecycleStatus.RETIRED,
    },
    CoinLifecycleStatus.EXCHANGED: set(),
    CoinLifecycleStatus.RETIRED: set(),
}


class TransitionError(Exception):
    pass


def can_transition(from_status, to_status):
    return to_status in _TRANSITIONS.get(from_status, set())


def transition(from_status, to_status):
    if not can_transition(from_status, to_status):
        raise TransitionError(
            f"Недопустимый переход из "
            f"{from_status.name} в {to_status.name}"
        )
    return to_status
