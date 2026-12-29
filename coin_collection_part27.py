# === Stage 27: Календарная сетка ===
# Project: CoinCollection
def build_rating_grid(year, month, rating_values):
    """
    Формирует календарную сетку на указанный месяц.
    
    :param year: год (int)
    :param month: номер месяца (1-12)
    :param rating_values: словарь {день: оценка} для отображения
    :return: строка с текстовой сеткой календаря
    """
    import calendar
    from calendar import monthrange

    first_weekday = calendar.day_name[calendar.firstweekday()]
    header = f"{calendar.month_name[month]} {year}"
    weekday_titles = "Пн Вт Ср Чт Пт Сб Вс"

    grid_lines = [f"{header}", weekday_titles]

    total_days = monthrange(year, month)[1]
    start_offset = calendar.monthrange(year, month)[0]

    for week_index in range(1, 6):
        cells = []
        for col in range(7):
            day = start_offset + (week_index - 1) * 7 + col
            if day > total_days:
                cells.append("  .")
                continue
            rating = rating_values.get(day, "—")
            cells.append(f"{day:>2} {rating}")
        grid_lines.append(" ".join(cells))

    return "\n".join(grid_lines)


def format_rating_table(year, month, rating_values):
    """
    Возвращает строку с оформленной таблицей оценок за месяц.
    """
    grid = build_rating_grid(year, month, rating_values)
    return grid
