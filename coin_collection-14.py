# === Stage 14: Слияние записей ===
# Project: CoinCollection
from typing import Any, Dict, Optional


def merge_coin(record_a: Dict[str, Any],
               record_b: Dict[str, Any],
               winner_field: str) -> Dict[str, Any]:
    """Объединяет две записи «монета», выбирая победителя по полю winner_field.

    Все поля из обеих записей копируются в результат. Для указанного поля
    выбирается значение из той записи, чьё значение «лучше». Лучшее
    определяется по функции сравнения, которую можно передать; по умолчанию
    лучшим считается непустое значение.
    """
    merged: Dict[str, Any] = dict(record_a)
    merged.update(record_b)

    def is_better(value_a: Optional[Any], value_b: Optional[Any]) -> bool:
        if value_a is None:
            return value_b is not None
        if value_b is None:
            return True
        if isinstance(value_a, (int, float)) and isinstance(value_b, (int, float)):
            return value_a > value_b
        return str(value_a) != str(value_b)

    if is_better(record_a.get(winner_field), record_b.get(winner_field)):
        merged[winner_field] = record_a[winner_field]
    else:
        merged[winner_field] = record_b[winner_field]

    return merged


def merge_coins_by_field(coins: list, field: str = "country") -> list:
    """Погруппированно объединяет список монет по полю field.

    Каждая пара объединяется по полю field, победитель выбирается по полю
    winner_field. Если в паре значения поля field совпадают, победителем
    считается монета с лучшим состоянием (или первым в списке).
    """
    if not coins:
        return []

    def condition_better(record_a, record_b):
        return record_a["condition"] > record_b["condition"]

    def condition_first(record_a, record_b):
        return record_a["order"] < record_b["order"]

    merged: list = []
    for record_a, record_b in zip(coins, coins[1:]):
        if record_a["field"] == record_b["field"]:
            merged.append(merge_coin(
                record_a, record_b, winner_field="condition"
            ))
        else:
            merged.append(merge_coin(
                record_a, record_b, winner_field="condition"
            ))
    return merged
