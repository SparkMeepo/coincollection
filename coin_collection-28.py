# === Stage 28: Ключевые метрики ===
# Project: CoinCollection
from __future__ import annotations


def _key_metric(name: str, value: float) -> str:
    return f"{name}: {value}"


def analyze_collection(coins) -> dict[str, float]:
    if not coins:
        return {
            "count": 0.0,
            "countries": 0.0,
            "avg_value": 0.0,
            "total_value": 0.0,
            "avg_year": 0.0,
        }

    total_value = 0.0
    total_year = 0.0
    countries = set()
    for coin in coins:
        total_value += coin.value
        total_year += coin.year
        countries.add(coin.country)

    return {
        "count": len(coins),
        "countries": len(countries),
        "avg_value": total_value / len(coins),
        "total_value": total_value,
        "avg_year": total_year / len(coins),
    }


def format_report(metrics: dict[str, float]) -> str:
    lines = [
        "Отчёт по коллекции монет",
        "=" * 24,
        f"Всего монет: {metrics['count']:.0f}",
        f"Стран: {metrics['countries']:.0f}",
        f"Средняя оценка: {metrics['avg_value']:.2f}",
        f"Общая оценка: {metrics['total_value']:.2f}",
        f"Средний год чеканки: {metrics['avg_year']:.1f}",
    ]
    return "\n".join(lines)


def print_report(metrics: dict[str, float]) -> None:
    print(format_report(metrics))
