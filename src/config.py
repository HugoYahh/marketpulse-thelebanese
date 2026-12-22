"""Central configuration for MarketPulse.

Every ticker and application setting is defined here
"""

import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SAMPLE_FILE = ROOT_DIR / "data" / "sample" / "prices_sample.csv"

BENCHMARK = {
    "ticker": "FCHI",
    "name": "CAC 40",
    "yahoo": "^FCHI",
    "bloomberg": "CAC Index",
    "market": "Euronext Paris",
    "currency": "EUR",
}

INSTRUMENTS = [
    {
        "ticker": "TTE",
        "name": "TotalEnergies SE",
        "yahoo": "TTE.PA",
        "bloomberg": "TTE FP Equity",
        "market": "Euronext Paris",
        "currency": "EUR",
    },
    {
        "ticker": "MC",
        "name": "LVMH",
        "yahoo": "MC.PA",
        "bloomberg": "MC FP Equity",
        "market": "Euronext Paris",
        "currency": "EUR",
    },
]

LOOKBACK = "1y"
INTERVAL = "1d"
TRADING_DAYS_PER_YEAR = 252
RISK_FREE_RATE = 0.0

# Data source: "yahoo", "sample" or "bloomberg".
DATA_SOURCE = os.getenv("MARKETPULSE_SOURCE", "yahoo")


def all_assets():
    """Return the benchmark first, then the instruments, in display order."""
    return [BENCHMARK, *INSTRUMENTS]


def all_tickers():
    """Return the canonical tickers of every series."""
    return [asset["ticker"] for asset in all_assets()]
