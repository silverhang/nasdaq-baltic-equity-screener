from __future__ import annotations

import pandas as pd

from .config import (
    EXTREME_NEGATIVE_EV_PENALTY,
    EXTREME_NEGATIVE_EV_THRESHOLD,
    HIGHER_IS_BETTER,
    NEGATIVE_MOMENTUM_PENALTY,
    SCORE_WEIGHTS,
    SMALL_CAP_PENALTY,
    SMALL_CAP_THRESHOLD,
)


def min_max_score(series: pd.Series, higher_is_better: bool) -> pd.Series:
    """Convert a raw metric into a 0-100 score."""
    s = series.astype(float)
    min_val = s.min()
    max_val = s.max()

    if pd.isna(min_val) or pd.isna(max_val) or min_val == max_val:
        return pd.Series([50.0] * len(series), index=series.index)

    scaled = (s - min_val) / (max_val - min_val)
    if not higher_is_better:
        scaled = 1 - scaled
    return scaled * 100


def apply_penalties(df: pd.DataFrame) -> pd.DataFrame:
    """Apply small sanity-check penalties to reduce distorted top rankings."""
    out = df.copy()
    out["penalty_points"] = 0.0

    negative_momentum = out["return_1y_pct"] < 0
    out.loc[negative_momentum, "penalty_points"] += NEGATIVE_MOMENTUM_PENALTY

    extreme_negative_ev = out["enterprise_value_eur_m"] < (
        EXTREME_NEGATIVE_EV_THRESHOLD * out["market_cap_eur_m"]
    )
    out.loc[extreme_negative_ev, "penalty_points"] += EXTREME_NEGATIVE_EV_PENALTY

    small_cap = out["market_cap_eur_m"] < SMALL_CAP_THRESHOLD
    out.loc[small_cap, "penalty_points"] += SMALL_CAP_PENALTY

    return out


def apply_scoring(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    for metric, weight in SCORE_WEIGHTS.items():
        score_col = f"{metric}_score"
        out[score_col] = min_max_score(out[metric], HIGHER_IS_BETTER[metric])
        out[f"{metric}_weighted"] = out[score_col] * weight

    weighted_cols = [f"{metric}_weighted" for metric in SCORE_WEIGHTS]
    out["raw_score"] = out[weighted_cols].sum(axis=1)
    out = apply_penalties(out)
    out["discrepancy_score"] = out["raw_score"] - out["penalty_points"]
    out = out.sort_values("discrepancy_score", ascending=False).reset_index(drop=True)
    out["final_rank"] = out.index + 1
    return out
