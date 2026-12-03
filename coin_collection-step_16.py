# === Stage 16: Избранное ===
# Project: CoinCollection
from typing import List, Set


class Coin:
    def __init__(self, name: str, country: str, year: int, condition: str):
        self.name = name
        self.country = country
        self.year = year
        self.condition = condition
        self.is_favorite: bool = False

    def __repr__(self):
        return f"Coin(name={self.name}, country={self.country}, year={self.year}, condition={self.condition})"


def set_favorite(coin: Coin, value: bool) -> None:
    coin.is_favorite = bool(value)


def is_favorite(coin: Coin) -> bool:
    return coin.is_favorite


def toggle_favorite(coin: Coin) -> None:
    coin.is_favorite = not coin.is_favorite


def get_favorites(coins: List[Coin]) -> Set[Coin]:
    return {coin for coin in coins if coin.is_favorite}


def remove_favorite(coins: List[Coin], coin: Coin) -> None:
    coin.is_favorite = False
