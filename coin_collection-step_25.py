# === Stage 25: Сравнение периодов ===
# Project: CoinCollection
import statistics
from collections import Counter


def compare_periods(coins, periods):
    """
    Сравнивает два периода коллекции монет по ключевым показателям.

    periods: список кортежей (start_year, end_year).
    Возвращает словарь со статистикой для каждого периода.
    """
    result = {}
    for start, end in periods:
        subset = [
            coin for coin in coins
            if start <= coin.year <= end
        ]
        result[(start, end)] = {
            'count': len(subset),
            'countries': Counter(coin.country for coin in subset),
            'avg_condition': statistics.mean(
                coin.condition for coin in subset
            ) if subset else 0.0,
            'avg_value': statistics.mean(
                coin.value for coin in subset
            ) if subset else 0.0,
            'years': sorted(set(coin.year for coin in subset)),
        }
    return result


def period_summary(period_name, stats):
    """
    Формирует краткое текстовое описание периода.
    """
    lines = [f"Период {period_name}"]
    if stats['count'] == 0:
        lines.append("монет не найдено")
        return "\n".join(lines)
    lines.append(f"Количество монет: {stats['count']}")
    lines.append(f"Среднее состояние: {stats['avg_condition']:.2f}")
    lines.append(f"Средняя оценка: {stats['avg_value']:.2f}")
    lines.append(f"Страны: {', '.join(stats['countries'].most_common())}")
    return "\n".join(lines)


def compare_two_periods(period_a, stats_a, period_b, stats_b):
    """
    Сравнивает два периода, возвращая разницу ключевых показателей.
    """
    return {
        'difference_in_count': stats_a['count'] - stats_b['count'],
        'difference_in_avg_condition':
            stats_a['avg_condition'] - stats_b['avg_condition'],
        'difference_in_avg_value':
            stats_a['avg_value'] - stats_b['avg_value'],
        'unique_in_a': set(stats_a['years']) - set(stats_b['years']),
        'unique_in_b': set(stats_b['years']) - set(stats_a['years']),
    }
