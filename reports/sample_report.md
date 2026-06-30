# Alpha Health Report

This report is generated from sanitized research inputs. It is not a production trading claim.

## 1. Summary

- Period: `2026-01-02` to `2026-01-31`
- Observations: `22`
- Status: `needs_review`
- Status note: Promising but requires deeper diagnostics and human review.

## 2. Performance Diagnostics

- Cumulative return: `3.51%`
- Active return vs benchmark: `2.47%`
- Annualized Sharpe: `8.2366`
- Max drawdown: `-0.44%`
- Average turnover: `41.18%`

## 3. IC Diagnostics

- Average IC: `0.0262`
- IC IR: `0.9676`
- Average Rank IC: `0.0256`
- Rank IC IR: `1.0364`

## 4. Flags

- `high_exposure:sector_tech`

## 5. Regime Diagnostics

### Volatility Regimes

- `high`: count `5`, avg return `0.02%`, Sharpe `0.6828`
- `low`: count `9`, avg return `0.19%`, Sharpe `21.4272`
- `medium`: count `8`, avg return `0.21%`, Sharpe `11.2304`

### Liquidity Regimes

- `normal`: count `17`, avg return `0.29%`, Sharpe `25.5825`
- `thin`: count `5`, avg return `-0.30%`, Sharpe `-41.7686`

## 6. Exposure Diagnostics

- `market_beta`: avg abs `0.1527`, max abs `0.2300`, drift `0.1100`
- `size`: avg abs `0.0686`, max abs `0.1400`, drift `0.2600`
- `value`: avg abs `0.2805`, max abs `0.4000`, drift `0.2200`
- `momentum`: avg abs `0.0986`, max abs `0.2100`, drift `0.2600`
- `sector_tech`: avg abs `0.3591`, max abs `0.5100`, drift `0.2900`
- `sector_financial`: avg abs `0.0600`, max abs `0.1200`, drift `0.2200`

## 7. Human Review Checklist

- Does the signal have a clear economic or behavioral intuition?
- Are data timestamps aligned without lookahead bias?
- Does turnover survive realistic transaction cost assumptions?
- Are regime weaknesses explainable and manageable?
- Should this candidate be kept, modified, paused, or retired?
