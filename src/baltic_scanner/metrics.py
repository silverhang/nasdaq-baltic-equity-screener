from __future__ import annotations

import numpy as np
import pandas as pd


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    denominator = denominator.replace(0, np.nan)
    return numerator / denominator


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Add core screening metrics."""
    out = df.copy()
    out["roe_pct"] = safe_divide(out["net_income_eur_m"], out["equity_eur_m"]) * 100
    out["pe"] = safe_divide(out["market_cap_eur_m"], out["net_income_eur_m"])
    out["ev_ebitda"] = safe_divide(out["enterprise_value_eur_m"], out["ebitda_eur_m"])
    out["ev_ebit"] = safe_divide(out["enterprise_value_eur_m"], out["ebit_eur_m"])
    out["net_debt_to_market_cap"] = safe_divide(out["net_debt_eur_m"], out["market_cap_eur_m"])
    out["return_1y_pct"] = out["price_change_1y_pct"]
    return out
