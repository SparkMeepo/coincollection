# === Stage 15: Массовое обновление ===
# Project: CoinCollection
from dataclasses import dataclass
from typing import Callable


@dataclass
class Coin:
    name: str
    country: str
    year: int
    condition: str
    grade: float = 0.0

    def matches(self, predicate: Callable[["Coin"], bool]) -> bool:
        return predicate(self)

    def update(self, transformer: Callable[["Coin"], "Coin"]) -> "Coin":
        return transformer(self)


def preview_changes(
    coins: list[Coin],
    predicate: Callable[["Coin"], bool],
    transformer: Callable[["Coin"], "Coin"],
) -> list[tuple[Coin, Coin]]:
    changes = []
    for coin in coins:
        if coin.matches(predicate):
            original = coin
            updated = transformer(coin)
            changes.append((original, updated))
    return changes


def apply_changes(
    coins: list[Coin],
    predicate: Callable[["Coin"], bool],
    transformer: Callable[["Coin"], "Coin"],
) -> list[Coin]:
    changes = preview_changes(coins, predicate, transformer)
    for original, updated in changes:
        for i, coin in enumerate(coins):
            if coin is original:
                coins[i] = updated
                break
    return coins


def example_usage() -> None:
    collection = [
        Coin("Liberty", "USA", 1909, "worn", grade=0.4),
        Coin("Eagle", "USA", 1909, "mint", grade=0.9),
        Coin("Franklin", "USA", 1963, "worn", grade=0.3),
        Coin("Sovereign", "UK", 1920, "mint", grade=0.8),
    ]

    def is_worn(coin: Coin) -> bool:
        return coin.condition == "worn"

    def bump_grade(coin: Coin) -> Coin:
        return coin.update(lambda c: Coin(
            name=c.name,
            country=c.country,
            year=c.year,
            condition=c.condition,
            grade=min(1.0, c.grade + 0.1),
        ))

    preview = preview_changes(collection, is_worn, bump_grade)
    for original, updated in preview:
        print(f"{original.name}: {original.grade} -> {updated.grade}")

    apply_changes(collection, is_worn, bump_grade)
    for coin in collection:
        print(f"{coin.name}: {coin.grade}")
