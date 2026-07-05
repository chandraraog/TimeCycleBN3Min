from datetime import datetime

from config import settings
from utils import (
    find_index,
    epoch_to_datetime,
    project_market_time,
)


def calculate_cycles(candles):
    """
    Calculate the current running cycle,
    next upcoming cycle and bar gap.
    """

    origin1_idx = find_index(candles, settings.cycle.origin_1)
    origin2_idx = find_index(candles, settings.cycle.origin_2)

    if origin1_idx is None or origin2_idx is None:
        raise Exception("Origin points not found.")

    bar_gap = origin2_idx - origin1_idx

    current_time = datetime.now()

    cycle_index = origin2_idx
    current_running = None

    while cycle_index < len(candles):

        candle_time = epoch_to_datetime(candles[cycle_index][0])

        if candle_time <= current_time:
            current_running = cycle_index

        cycle_index += bar_gap

    next_upcoming = None

    if current_running is not None:
        next_upcoming = current_running + bar_gap

    return current_running, next_upcoming, bar_gap


def get_current_cycle(candles, current_running):
    """
    Return current cycle information.
    """

    if current_running is None:
        return None

    candle = candles[current_running]

    return {
        "datetime": epoch_to_datetime(candle[0]),
        "open": candle[1],
        "high": candle[2],
        "low": candle[3],
        "close": candle[4],
        "volume": candle[5]
    }


def get_next_cycle_time(candles, current_running, next_upcoming):
    """
    Return the next cycle datetime.
    """

    if next_upcoming is None:
        return None

    if next_upcoming < len(candles):
        return epoch_to_datetime(candles[next_upcoming][0])

    bars_left = next_upcoming - current_running

    current_time = epoch_to_datetime(
        candles[current_running][0]
    )

    return project_market_time(current_time, bars_left)
