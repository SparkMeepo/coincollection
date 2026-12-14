# === Stage 20: Общая сводка ===
# Project: CoinCollection
def summarize_coins(coins):
    """
    Сводка по коллекции монет: общее количество,
    распределение по странам и самые свежие записи.
    """
    if not coins:
        return {
            "count": 0,
            "by_country": {},
            "latest": [],
        }

    counts = {}
    for coin in coins:
        country = coin["country"]
        counts[country] = counts.get(country, 0) + 1

    latest = sorted(
        coins,
        key=lambda c: (c["year"], c["name"]),
        reverse=True,
    )
    latest = latest[:5]

    return {
        "count": len(coins),
        "by_country": dict(sorted(counts.items(), key=lambda kv: kv[1], reverse=True)),
        "latest": latest,
    }


if __name__ == "__main__":
    sample = [
        {"name": "Rubel", "country": "Russia", "year": 2020, "condition": "mint"},
        {"name": "Euro", "country": "Germany", "year": 2019, "condition": "good"},
        {"name": "Yen", "country": "Japan", "year": 2021, "condition": "mint"},
        {"name": "Dinar", "country": "Iraq", "year": 2018, "condition": "fair"},
        {"name": "Rubel", "country": "Russia", "year": 2015, "condition": "worn"},
    ]
    summary = summarize_coins(sample)
    print("Total:", summary["count"])
    print("By country:", summary["by_country"])
    print("Latest:", summary["latest"])
