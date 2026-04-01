from __future__ import annotations

import pandas as pd

from .data_loader import load_fundamentals
from .metrics import add_metrics
from .scoring import apply_scoring


def run_pipeline(input_path: str, output_path: str) -> pd.DataFrame:
    """Run the full screening pipeline and save results."""
    df = load_fundamentals(input_path)
    df = add_metrics(df)
    df = apply_scoring(df)

    display_columns = [
        "ticker",
        "company",
        "market_cap_eur_m",
        "roe_pct",
        "pe",
        "ev_ebitda",
        "ev_ebit",
        "net_debt_to_market_cap",
        "return_1y_pct",
        "discrepancy_score",
        "final_rank",
    ]

    final_df = df[display_columns].copy()
    final_df = final_df.round(2)
    final_df.to_csv(output_path, index=False)
    return final_df
