"""Small dependency-free metric functions for alpha diagnostics."""

from __future__ import annotations

import math
from collections.abc import Iterable


def mean(values: Iterable[float]) -> float:
    data = list(values)
    if not data:
        return 0.0
    return sum(data) / len(data)


def stdev(values: Iterable[float]) -> float:
    data = list(values)
    if len(data) < 2:
        return 0.0
    avg = mean(data)
    variance = sum((x - avg) ** 2 for x in data) / (len(data) - 1)
    return math.sqrt(variance)


def annualized_sharpe(returns: Iterable[float], periods_per_year: int = 252) -> float:
    data = list(returns)
    sigma = stdev(data)
    if sigma == 0:
        return 0.0
    return mean(data) / sigma * math.sqrt(periods_per_year)


def cumulative_return(returns: Iterable[float]) -> float:
    value = 1.0
    for ret in returns:
        value *= 1.0 + ret
    return value - 1.0


def max_drawdown(returns: Iterable[float]) -> float:
    equity = 1.0
    peak = 1.0
    worst = 0.0
    for ret in returns:
        equity *= 1.0 + ret
        peak = max(peak, equity)
        drawdown = equity / peak - 1.0
        worst = min(worst, drawdown)
    return worst


def information_ratio(values: Iterable[float]) -> float:
    data = list(values)
    sigma = stdev(data)
    if sigma == 0:
        return 0.0
    return mean(data) / sigma


def safe_round(value: float, digits: int = 4) -> float:
    return round(value, digits)
