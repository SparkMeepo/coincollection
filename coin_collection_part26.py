# === Stage 26: Пробелы в серии ===
# Project: CoinCollection
def find_year_gaps(coin_records):
    """Найти пропуски в серии по годам.

    coin_records — список словарей вида {'year': int}.
    Возвращает список кортежей (start, end), где между start и end
    отсутствует хотя бы один год.
    """
    years = sorted(set(r.get("year") for r in coin_records if r.get("year") is not None))
    if len(years) < 2:
        return []

    gaps = []
    for i in range(1, len(years)):
        prev, cur = years[i - 1], years[i]
        if cur - prev > 1:
            gaps.append((prev, cur))
    return gaps


def find_year_gaps_with_min(coin_records, min_gap=2):
    """Найти пропуски длиной не менее min_gap.

    min_gap — минимальная длина пропуска, чтобы его учитывали.
    По умолчанию пропуск считается, если между годами хотя бы один
    пропущенный год (min_gap == 2).
    """
    years = sorted(set(r.get("year") for r in coin_records if r.get("year") is not None))
    if len(years) < 2:
        return []

    gaps = []
    for i in range(1, len(years)):
        prev, cur = years[i - 1], years[i]
        if cur - prev >= min_gap:
            gaps.append((prev, cur))
    return gaps


def find_year_gaps_full_span(coin_records):
    """Найти пропуски относительно полного диапазона лет.

    Если в коллекции есть минимальный и максимальный год, а между
    отдельными группами монет есть дыры, вернуть их.
    """
    years = sorted(set(r.get("year") for r in coin_records if r.get("year") is not None))
    if len(years) < 2:
        return []

    gaps = []
    for i in range(1, len(years)):
        prev, cur = years[i - 1], years[i]
        if cur - prev > 1:
            gaps.append((prev + 1, cur - 1))
    return gaps


def format_gaps_report(gaps):
    """Сформировать строку-отчёт о пропусках.

    gaps — список кортежей (start, end).
    """
    if not gaps:
        return "Пропусков в серии по годам не обнаружено."
    parts = []
    for start, end in gaps:
        if start == end:
            parts.append(f"{start}")
        else:
            parts.append(f"{start}-{end}")
    return "Пропуски: " + ", ".join(parts) + "."
