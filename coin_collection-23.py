# === Stage 23: Серии по дням ===
# Project: CoinCollection
import datetime
from typing import List, Dict, Tuple


def calculate_consecutive_days(actions: List[Dict[str, datetime.date]]) -> Tuple[int, List[Tuple[int, int]]]:
    """
    Вычисляет максимальную серию подряд идущих дней с действиями над монетами.
    """
    if not actions:
        return 0, []

    sorted_actions = sorted(actions, key=lambda x: x["date"])
    longest_series = 1
    current_series = 1
    series_details = []
    prev_date = sorted_actions[0]["date"]

    for action in sorted_actions[1:]:
        current_date = action["date"]
        days_diff = (current_date - prev_date).days

        if days_diff == 1:
            current_series += 1
            if current_series > longest_series:
                longest_series = current_series
        elif days_diff > 1:
            current_series = 1

        prev_date = current_date

    for series_length in range(longest_series, 0, -1):
        for i in range(len(sorted_actions) - series_length + 1):
            series_dates = [sorted_actions[i + j]["date"] for j in range(series_length)]
            is_consecutive = all(
                (series_dates[j + 1] - series_dates[j]).days == 1
                for j in range(len(series_dates) - 1)
            )
            if is_consecutive:
                series_details.append((i, series_length))
                break

    return longest_series, series_details
