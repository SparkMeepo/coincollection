# === Stage 19: Просмотр истории ===
# Project: CoinCollection
def format_coin_history(coin):
    if not coin:
        return "Нет данных о монете."

    lines = []
    lines.append("=== История монеты ===")
    lines.append(f"Название: {coin.get('name', 'Неизвестно')}")
    lines.append(f"Страна: {coin.get('country', 'Неизвестно')}")
    lines.append(f"Год: {coin.get('year', 'Неизвестно')}")

    condition = coin.get('condition', 'Неизвестно')
    lines.append(f"Состояние: {format_condition(condition)}")

    grade = coin.get('grade')
    if grade:
        lines.append(f"Оценка: {format_grade(grade)}")

    lines.append("=== Конец ===")
    return "\n".join(lines)


def format_condition(condition):
    if isinstance(condition, str):
        return condition.capitalize()
    if isinstance(condition, (int, float)):
        return f"{condition:.2f}"
    return str(condition)


def format_grade(grade):
    if isinstance(grade, dict):
        return f"Оценка: {grade.get('value', 'Неизвестно')} баллов ({grade.get('scale', 'unknown')})"
    if isinstance(grade, str):
        return f"Оценка: {grade}"
    if isinstance(grade, (int, float)):
        return f"Оценка: {grade}"
    return str(grade)


if __name__ == "__main__":
    sample_coin = {
        "name": "Полтина",
        "country": "Россия",
        "year": 1701,
        "condition": 98.5,
        "grade": {"value": 4.5, "scale": "Sheldon"},
    }

    print(format_coin_history(sample_coin))

    empty_coin = None
    print(format_coin_history(empty_coin))
