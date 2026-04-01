from __future__ import annotations

import pandas as pd


REQUIRED_COLUMNS = [
    "ticker",
    "company",
    "market_cap_eur_m",
    "net_income_eur_m",
    "equity_eur_m",
    "enterprise_value_eur_m",
    "ebitda_eur_m",
    "ebit_eur_m",
    "net_debt_eur_m",
    "price_change_1y_pct",
]


def load_fundamentals(path: str) -> pd.DataFrame:
    """Load and validate input fundamentals."""
    df = pd.read_csv(path)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df.copy()
