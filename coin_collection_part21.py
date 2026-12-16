# === Stage 21: Недельный отчёт ===
# Project: CoinCollection
import datetime


def format_condition(state):
    state = (state or "").strip()
    if not state:
        return "-"
    return state.capitalize()


def format_coin(coin):
    return f"{coin['name']:<16} {coin['country']:<12} {coin['year']:<6} {format_condition(coin['state'])}"


def compute_value(coin, value_map):
    country = coin.get("country", "").lower()
    year = coin.get("year", 0)
    state = coin.get("state", "").lower()
    key = f"{country} {year} {state}"
    if key in value_map:
        return value_map[key]
    return value_map.get(f"{country} {state}", 0)


def build_report(coins, value_map):
    today = datetime.date.today().isoformat()
    lines = [f"Недельный отчёт по коллекции монет ({today})", "=" * 60, ""]
    for coin in coins:
        value = compute_value(coin, value_map)
        lines.append(format_coin(coin))
        lines.append(f"{'':60} Оценка: {value} руб.")
    lines.append("=" * 60)
    lines.append(f"Итого монет: {len(coins)}")
    return "\n".join(lines)


if __name__ == "__main__":
    coins = [
        {"name": "5 копеек", "country": "Россия", "year": 1991, "state": "Х/СВ"},
        {"name": "1 рубль", "country": "Россия", "year": 2000, "state": "СВ"},
        {"name": "10 долларов", "country": "США", "year": 1964, "state": "С/У"},
    ]
    value_map = {
        "россия 1991 х/св": 150,
        "россия 2000 св": 50,
        "сша 1964 с/у": 2500,
    }
    print(build_report(coins, value_map))
