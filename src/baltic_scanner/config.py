"""Project configuration constants."""

SCORE_WEIGHTS = {
    "roe_pct": 0.30,
    "pe": 0.20,
    "ev_ebitda": 0.12,
    "ev_ebit": 0.12,
    "net_debt_to_market_cap": 0.16,
    "return_1y_pct": 0.10,
}

HIGHER_IS_BETTER = {
    "roe_pct": True,
    "pe": False,
    "ev_ebitda": False,
    "ev_ebit": False,
    "net_debt_to_market_cap": False,
    "return_1y_pct": True,
}

# Small penalty framework to prevent extreme outliers from dominating a simple demo score.
NEGATIVE_MOMENTUM_PENALTY = 20.0
EXTREME_NEGATIVE_EV_THRESHOLD = -0.50  # EV below -50% of market cap
EXTREME_NEGATIVE_EV_PENALTY = 25.0

SMALL_CAP_THRESHOLD = 50.0
SMALL_CAP_PENALTY = 20.0
