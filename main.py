from telegram_alert import send_message
from fyers_client import fetch_history
from cycle_engine import (
    calculate_cycles,
    get_current_cycle,
    get_next_cycle_time,
)
from datetime import datetime


def main():

    print("=" * 60)
    print("BankNifty 3-Min Cycle Bot")
    print("=" * 60)

    try:
        # Fetch historical candles
        candles = fetch_history()

        # Calculate cycles
        current_running, next_upcoming, bar_gap = calculate_cycles(candles)

        print(f"\nBar Gap : {bar_gap}")

        # Current cycle
        current_cycle = get_current_cycle(candles, current_running)

        if current_cycle:

            print("\nCurrent Running Cycle")
            print("-" * 40)
            print(
                f"Date : {current_cycle['datetime']:%Y-%m-%d %H:%M}"
            )
            print(f"High : {current_cycle['high']}")
            print(f"Low  : {current_cycle['low']}")

        # Next cycle
        next_cycle = get_next_cycle_time(
            candles,
            current_running,
            next_upcoming,
        )

        if next_cycle:

            print("\nNext Upcoming Cycle")
            print("-" * 40)
            print(next_cycle.strftime("%Y-%m-%d %H:%M"))

        # Telegram Alert
        if (
            current_cycle
            and current_cycle["datetime"].strftime("%Y-%m-%d %H:%M")
            == datetime.now().strftime("%Y-%m-%d %H:%M")
        ):

            message = f"""
📈 BANKNIFTY 3 Min Cycle Closed

Date : {current_cycle['datetime']:%Y-%m-%d %H:%M}

High : {current_cycle['high']}

Low  : {current_cycle['low']}
"""

            send_message(message)

    except Exception as ex:

        print(f"\nApplication Error: {ex}")


import time


def run_scheduler():
    """
    Run the bot continuously every 3 minutes.
    """

    print("BankNifty Cycle Bot Started...")

    while True:

        try:
            main()

        except Exception as ex:
            print(f"Error: {ex}")

        print("Waiting 3 minutes...\n")

        time.sleep(180)


if __name__ == "__main__":
    run_scheduler()
