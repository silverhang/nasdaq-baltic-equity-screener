# Nasdaq Baltic Equity Screener

A Python-based equity screening tool for Nasdaq Baltic listed companies, designed to identify potentially mispriced stocks using valuation, profitability, and balance sheet metrics.

## Overview

This project automates the collection, processing, and ranking of financial data across Baltic equities. It applies a structured scoring framework to highlight potentially attractive investment opportunities.

The tool is intended as a first-pass screening system, similar to workflows used in equity research.

## Key Features

- Screens Nasdaq Baltic listed companies using a structured fundamentals dataset
- Computes core financial metrics:
  - Return on Equity (ROE)
  - Price-to-Earnings (P/E)
  - EV/EBITDA
  - EV/EBIT
  - Net Debt / Market Cap
- Applies a composite scoring model
- Produces ranked output for further analysis

## How It Works

1. Load financial data
2. Compute derived metrics (EV, leverage, profitability)
3. Normalize each metric
4. Apply weighted scoring
5. Penalize extreme balance sheet anomalies and weak recent price action
6. Rank companies based on composite score

## Scoring Methodology

The ranking model combines:

- **Value metrics (lower is better):**
  - P/E
  - EV/EBITDA
  - EV/EBIT

- **Profitability metrics (higher is better):**
  - ROE

- **Balance sheet strength:**
  - Net Debt / Market Cap

- **Market signal:**
  - 1Y share price performance

Each metric is normalized and weighted to produce a final composite score.

To avoid obviously distorted results, the public demo version also applies modest penalties for:

- extreme negative enterprise value relative to market cap
- negative 1Y price performance

**Note:** This is a heuristic screening tool, not a full valuation model.

## Business Relevance

This project reflects practical skills relevant to equity research and financial analysis:

- Financial data structuring and cleaning
- Application of valuation frameworks
- Ranking and screening logic design
- Building repeatable analytical workflows

The approach mirrors early-stage stock screening used in investment analysis.

## Project Structure

```text
nasdaq-baltic-equity-screener/
│
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── src/
│   ├── main.py
│   └── baltic_scanner/
│       ├── __init__.py
│       ├── data_loader.py
│       ├── metrics.py
│       ├── scoring.py
│       ├── pipeline.py
│       └── config.py
│
├── sample_data/
│   └── baltic_sample_fundamentals.csv
│
├── output/
│   └── sample_ranked_results.csv
│
└── tests/
    └── test_pipeline.py
```

## Usage

```bash
pip install -r requirements.txt
python src/main.py
```

## Example Output

See `output/sample_ranked_results.csv`.

## Tech Stack

- Python
- pandas
- numpy

## Future Improvements

- Integration with live financial data sources
- More advanced valuation models
- Sector-relative scoring adjustments
- Excel or dashboard output
