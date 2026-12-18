# === Stage 22: Скользящее среднее ===
# Project: CoinCollection
import statistics


def moving_average(values, window):
    """
    Считает скользящее среднее по числовому показателю монет.

    values - последовательность числовых значений, связанных с монетами
             (например, оценки или цены).
    window - размер скользящего окна (сколько последних монет учитывать).

    Возвращает список средних значений для каждого положения окна.
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным числом")

    averages = []
    for i in range(len(values) - window + 1):
        window_values = values[i:i + window]
        averages.append(statistics.mean(window_values))

    return averages


def moving_average_with_replacement(values, window):
    """
    Скользящее среднее с повторным использованием значений.

    В отличие от обычного окна, здесь каждое значение участвует в
    ровно window вычислений (всё окно дополняется повторами).

    Возвращает список средних значений той же длины, что и входной список.
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным числом")

    averages = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        end = min(len(values), i + 1)
        window_values = values[start:end]
        window_values += values[start:] * (window - len(window_values))
        averages.append(statistics.mean(window_values))

    return averages


class CoinValueSeries:
    """
    Хранит числовую последовательность оценок монет и предоставляет
    удобные методы для расчёта скользящего среднего.
    """

    def __init__(self, values):
        self.values = list(values)

    def add_value(self, value):
        self.values.append(value)

    def get_moving_average(self, window):
        return moving_average(self.values, window)

    def get_moving_average_with_replacement(self, window):
        return moving_average_with_replacement(self.values, window)

    def get_last_average(self, window):
        averages = self.get_moving_average(window)
        if not averages:
            return None
        return averages[-1]

    def __len__(self):
        return len(self.values)
