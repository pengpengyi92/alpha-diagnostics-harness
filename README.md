# Alpha Diagnostics Harness

Alpha Diagnostics Harness is a small, runnable Python project for diagnosing
factor / alpha research candidates.

It is designed for **Full-Stack AI Quant** work:

```text
QR intuition -> QD implementation -> QT risk sense -> AI Harness delivery
```

The project does not contain proprietary alpha formulas, private data, trading
signals, portfolio weights, or production trading logic. It uses synthetic
sample data and produces a review-oriented health report.

## What It Does

Given a factor return CSV and optional exposure CSV, the CLI generates an
`Alpha Health Report` with:

- annualized Sharpe
- cumulative return
- max drawdown
- IC / Rank IC summary
- turnover pressure
- exposure drift
- volatility and liquidity regime diagnostics
- final research status

## Quick Start

Run from the repository root:

```powershell
$env:PYTHONPATH = "src"
py -m alpha_diagnostics.cli examples/sample_factor_returns.csv `
  --exposures examples/sample_exposures.csv `
  --out reports/sample_report.md
```

Run tests:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests
```

## Input Format

Factor return CSV:

```text
date,factor_return,benchmark_return,turnover,ic,rank_ic,volatility_regime,liquidity_regime
```

Exposure CSV:

```text
date,market_beta,size,value,momentum,sector_tech,sector_financial
```

Additional exposure columns are allowed. The harness treats all non-date columns
as exposure series.

## Status Labels

- `validated_candidate`: healthy research candidate, still not production.
- `needs_review`: useful but requires deeper review.
- `retire_or_research_further`: failure signals are too strong for current form.

## Public / Private Boundary

This project is public-safe. It shows diagnostics infrastructure, not alpha
secrets.

When adding real work later:

- keep raw formulas private
- use sanitized factor names
- export only aggregated diagnostics
- avoid private data, performance claims, and platform-specific expressions

## Copyright

© 2026 Pengyi Peng. All rights reserved.

Original concept, architecture, writing, and implementation by Pengyi Peng.
