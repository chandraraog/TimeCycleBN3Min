"""
Application Configuration
"""

import os
from dataclasses import dataclass
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()


# =====================================
# Credentials
# =====================================

@dataclass(frozen=True)
class FyersConfig:
    client_id: str
    access_token: str


@dataclass(frozen=True)
class TelegramConfig:
    bot_token: str
    chat_id: str


# =====================================
# Trading Settings
# =====================================

@dataclass(frozen=True)
class TradeConfig:
    symbol: str
    resolution: str
    range_from: str
    range_to: str


# =====================================
# Cycle Settings
# =====================================

@dataclass(frozen=True)
class CycleConfig:
    origin_1: str
    origin_2: str


# =====================================
# Settings
# =====================================

class Settings:

    def __init__(self):

        self.fyers = FyersConfig(
            client_id=os.getenv("FYERS_CLIENT_ID", ""),
            access_token=os.getenv("FYERS_ACCESS_TOKEN", "")
        )

        self.telegram = TelegramConfig(
            bot_token=os.getenv("TELEGRAM_BOT_TOKEN", ""),
            chat_id=os.getenv("TELEGRAM_CHAT_ID", "")
        )

        self.trade = TradeConfig(
            symbol="NSE:NIFTYBANK-INDEX",
            resolution="3",
            range_from="2026-05-21",
            range_to=datetime.now().strftime("%Y-%m-%d")
        )

        self.cycle = CycleConfig(
            origin_1="2026-05-21 13:03",
            origin_2="2026-05-26 09:39"
        )


settings = Settings()
