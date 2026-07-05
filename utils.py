from datetime import datetime, timedelta


def epoch_to_datetime(epoch):
    """
    Convert Unix timestamp to datetime.
    """
    return datetime.fromtimestamp(epoch)


def datetime_to_string(dt):
    """
    Format datetime as YYYY-MM-DD HH:MM
    """
    return dt.strftime("%Y-%m-%d %H:%M")


def find_index(candles, target_datetime):
    """
    Find candle index for the given datetime string.
    """

    for index, candle in enumerate(candles):

        candle_time = epoch_to_datetime(candle[0])

        if datetime_to_string(candle_time) == target_datetime:
            return index

    return None


def next_trading_day(dt):
    """
    Move to next trading day (skip weekends).
    """

    dt = dt + timedelta(days=1)

    while dt.weekday() >= 5:
        dt = dt + timedelta(days=1)

    return dt.replace(hour=9, minute=15, second=0, microsecond=0)


def project_market_time(start_time, bars):
    """
    Project future candle time considering market hours.
    """

    current = start_time

    while bars > 0:

        current += timedelta(minutes=3)

        # Skip weekends
        if current.weekday() >= 5:
            current = next_trading_day(current)
            continue

        market_open = current.replace(
            hour=9,
            minute=15,
            second=0,
            microsecond=0
        )

        market_close = current.replace(
            hour=15,
            minute=27,
            second=0,
            microsecond=0
        )

        if current < market_open:
            current = market_open

        elif current > market_close:
            current = next_trading_day(current)

        bars -= 1

    return current
