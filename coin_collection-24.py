# === Stage 24: Прогноз сроков ===
# Project: CoinCollection
from datetime import datetime, timedelta


INTERVAL_LENGTHS = (30, 60, 90, 180, 365)


def predict_upcoming_dates(history):
    predicted = []
    for i, gap in enumerate(INTERVAL_LENGTHS):
        last = history[-1] if history else datetime.now()
        offset = gap * (i + 1)
        predicted.append(last + timedelta(days=offset))
    return predicted


def forecast_next_intervals(history, count=3):
    if not history:
        now = datetime.now()
        return [now + timedelta(days=g) for g in INTERVAL_LENGTHS[:count]]
    last = history[-1]
    return [last + timedelta(days=g) for g in INTERVAL_LENGTHS[:count]]


def estimate_next_value(history, base=10.0, growth=0.05):
    if not history:
        return base
    last = history[-1]
    if last <= 0:
        return base
    return round(last * (1 + growth), 2)


def project_collection(history, days=365):
    forecast = predict_upcoming_dates(history)
    values = [estimate_next_value(history) for _ in forecast]
    return list(zip(forecast, values))
