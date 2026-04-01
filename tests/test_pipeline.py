from pathlib import Path
import sys
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_PATH))

from baltic_scanner.pipeline import run_pipeline
from baltic_scanner.metrics import safe_divide, add_metrics
from baltic_scanner.scoring import apply_scoring


def test_pipeline_runs(tmp_path):
    output_file = tmp_path / "results.csv"
    result = run_pipeline(
        input_path=str(PROJECT_ROOT / "sample_data" / "baltic_sample_fundamentals.csv"),
        output_path=str(output_file),
    )
    assert not result.empty
    assert "discrepancy_score" in result.columns
    assert output_file.exists()


def test_higher_roe_ranks_better():
    """A company with clearly superior fundamentals should rank above a weaker one."""
    df = pd.DataFrame({
        "ticker": ["GOOD", "BAD"],
        "company": ["Good Co", "Bad Co"],
        "market_cap_eur_m": [100, 100],
        "net_income_eur_m": [30, 2],
        "equity_eur_m": [50, 50],
        "enterprise_value_eur_m": [90, 200],
        "ebitda_eur_m": [40, 10],
        "ebit_eur_m": [35, 8],
        "net_debt_eur_m": [-10, 100],
        "price_change_1y_pct": [25, -10],
    })

    df = add_metrics(df)
    ranked = apply_scoring(df)

    good_rank = ranked.loc[ranked["ticker"] == "GOOD", "final_rank"].values[0]
    bad_rank = ranked.loc[ranked["ticker"] == "BAD", "final_rank"].values[0]
    assert good_rank < bad_rank, "Superior fundamentals should produce a better (lower) rank"


def test_safe_divide_zero_denominator():
    """Zero denominators should return NaN, not raise an error."""
    numerator = pd.Series([10.0, 20.0, 30.0])
    denominator = pd.Series([2.0, 0.0, 5.0])
    result = safe_divide(numerator, denominator)

    assert result[0] == 5.0
    assert np.isnan(result[1]), "Division by zero should yield NaN"
    assert result[2] == 6.0
