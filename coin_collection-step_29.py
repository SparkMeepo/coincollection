# === Stage 29: Взвешенный рейтинг ===
# Project: CoinCollection
from dataclasses import dataclass, field
from typing import Dict, Tuple


@dataclass
class CoinRating:
    """Взвешенная оценка монеты по нескольким показателям.

    Каждый показатель имеет имя, значение в диапазоне 0..100 и вес.
    Итоговая оценка вычисляется как взвешенная сумма значений.
    """

    name: str = "rating"
    indicators: Dict[str, Tuple[float, float]] = field(default_factory=dict)
    weights: Dict[str, float] = field(default_factory=dict)

    def add_indicator(self, name: str, value: float, max_value: float = 100.0) -> None:
        """Добавить или перезаписать показатель с текущим значением."""
        self.indicators[name] = (value, max_value)

    def set_weight(self, name: str, weight: float) -> None:
        """Установить вес показателя."""
        self.weights[name] = weight

    def remove_indicator(self, name: str) -> None:
        """Удалить показатель и его вес, если он был задан."""
        self.indicators.pop(name, None)
        self.weights.pop(name, None)

    def set_value(self, name: str, value: float, max_value: float = 100.0) -> None:
        """Изменить значение показателя, сохранив его вес."""
        self.indicators[name] = (value, max_value)

    def normalized_value(self, name: str) -> float:
        """Нормализованное значение показателя в диапазоне 0..1."""
        if name not in self.indicators:
            return 0.0
        value, max_value = self.indicators[name]
        if max_value <= 0:
            return 0.0
        return value / max_value

    def weighted_score(self) -> float:
        """Вычислить взвешенную оценку по заданным весам."""
        if not self.weights:
            return 0.0
        total_weight = sum(self.weights.values())
        if total_weight <= 0:
            return 0.0
        weighted_sum = 0.0
        for name, weight in self.weights.items():
            if name in self.indicators:
                weighted_sum += self.normalized_value(name) * weight
        return weighted_sum / total_weight

    def to_dict(self) -> Dict[str, object]:
        """Сериализовать объект в словаре."""
        return {
            "name": self.name,
            "indicators": dict(self.indicators),
            "weights": dict(self.weights),
            "score": self.weighted_score(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, object]) -> "CoinRating":
        """Создать объект из словаря, полученного с помощью to_dict."""
        rating = cls(name=data.get("name", "rating"))
        for key, (value, max_value) in data.get("indicators", {}).items():
            rating.add_indicator(key, value, max_value)
        for key, weight in data.get("weights", {}).items():
            rating.set_weight(key, weight)
        return rating


def build_rating(
    name: str,
    indicators: Dict[str, float],
    weights: Dict[str, float],
    max_value: float = 100.0,
) -> CoinRating:
    """Собрать объект оценки по списку показателей и весам."""
    rating = CoinRating(name=name)
    for key, value in indicators.items():
        rating.add_indicator(key, value, max_value)
    for key, weight in weights.items():
        rating.set_weight(key, weight)
    return rating


def demonstrate() -> None:
    rating = build_rating(
        "coin_quality",
        {"cleanliness": 95.0, "rarity": 80.0, "historical": 70.0},
        {"cleanliness": 0.5, "rarity": 0.3, "historical": 0.2},
    )
    print("Индикаторы:", rating.indicators)
    print("Веса:", rating.weights)
    print("Взвешенная оценка:", round(rating.weighted_score(), 2))


if __name__ == "__main__":
    demonstrate()
