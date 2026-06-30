"""Alpha health diagnostics."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from alpha_diagnostics.metrics import (
    annualized_sharpe,
    cumulative_return,
    information_ratio,
    max_drawdown,
    mean,
    safe_round,
    stdev,
)


@dataclass(frozen=True)
class DiagnosticConfig:
    min_abs_ic: float = 0.015
    min_ic_ir: float = 0.20
    max_turnover: float = 0.65
    max_drawdown: float = -0.08
    max_abs_exposure: float = 0.45
    max_exposure_drift: float = 0.35


def _series(records: list[dict[str, Any]], key: str) -> list[float]:
    return [float(record[key]) for record in records]


def _regime_stats(records: list[dict[str, Any]], regime_key: str) -> dict[str, dict[str, float]]:
    buckets: dict[str, list[float]] = defaultdict(list)
    for record in records:
        buckets[str(record[regime_key])].append(float(record["factor_return"]))
    return {
        regime: {
            "count": len(values),
            "avg_return": safe_round(mean(values)),
            "sharpe": safe_round(annualized_sharpe(values)),
        }
        for regime, values in sorted(buckets.items())
    }


def _exposure_summary(exposures: list[dict[str, Any]], config: DiagnosticConfig) -> dict[str, Any]:
    if not exposures:
        return {"available": False, "columns": [], "flags": []}

    columns = [key for key in exposures[0].keys() if key != "date"]
    summaries = {}
    flags = []
    for column in columns:
        values = [float(row[column]) for row in exposures]
        avg_abs = mean(abs(value) for value in values)
        drift = values[-1] - values[0]
        max_abs = max(abs(value) for value in values)
        summaries[column] = {
            "avg_abs": safe_round(avg_abs),
            "max_abs": safe_round(max_abs),
            "drift": safe_round(drift),
        }
        if max_abs > config.max_abs_exposure:
            flags.append(f"high_exposure:{column}")
        if abs(drift) > config.max_exposure_drift:
            flags.append(f"exposure_drift:{column}")

    return {
        "available": True,
        "columns": columns,
        "summary": summaries,
        "flags": flags,
    }


def _status_from_flags(flags: list[str]) -> str:
    severe_prefixes = ("drawdown", "weak_ic", "high_turnover")
    severe = sum(1 for flag in flags if flag.startswith(severe_prefixes))
    if severe >= 3:
        return "retire_or_research_further"
    if flags:
        return "needs_review"
    return "validated_candidate"


def diagnose_alpha(
    factor_records: list[dict[str, Any]],
    exposures: list[dict[str, Any]] | None = None,
    config: DiagnosticConfig | None = None,
) -> dict[str, Any]:
    if not factor_records:
        raise ValueError("factor_records cannot be empty")

    cfg = config or DiagnosticConfig()
    exposures = exposures or []

    returns = _series(factor_records, "factor_return")
    benchmark_returns = _series(factor_records, "benchmark_return")
    active_returns = [ret - bench for ret, bench in zip(returns, benchmark_returns, strict=True)]
    turnovers = _series(factor_records, "turnover")
    ic_values = _series(factor_records, "ic")
    rank_ic_values = _series(factor_records, "rank_ic")

    summary = {
        "observations": len(factor_records),
        "start_date": factor_records[0]["date"],
        "end_date": factor_records[-1]["date"],
        "avg_return": safe_round(mean(returns)),
        "active_return": safe_round(cumulative_return(active_returns)),
        "cumulative_return": safe_round(cumulative_return(returns)),
        "volatility": safe_round(stdev(returns)),
        "sharpe": safe_round(annualized_sharpe(returns)),
        "max_drawdown": safe_round(max_drawdown(returns)),
        "avg_turnover": safe_round(mean(turnovers)),
        "avg_ic": safe_round(mean(ic_values)),
        "ic_ir": safe_round(information_ratio(ic_values)),
        "avg_rank_ic": safe_round(mean(rank_ic_values)),
        "rank_ic_ir": safe_round(information_ratio(rank_ic_values)),
    }

    flags: list[str] = []
    if abs(summary["avg_ic"]) < cfg.min_abs_ic or summary["ic_ir"] < cfg.min_ic_ir:
        flags.append("weak_ic_stability")
    if summary["avg_turnover"] > cfg.max_turnover:
        flags.append("high_turnover")
    if summary["max_drawdown"] < cfg.max_drawdown:
        flags.append("drawdown_breach")

    exposure_summary = _exposure_summary(exposures, cfg)
    flags.extend(exposure_summary.get("flags", []))

    volatility_regimes = _regime_stats(factor_records, "volatility_regime")
    liquidity_regimes = _regime_stats(factor_records, "liquidity_regime")

    diagnostics = {
        "summary": summary,
        "flags": flags,
        "status": _status_from_flags(flags),
        "volatility_regimes": volatility_regimes,
        "liquidity_regimes": liquidity_regimes,
        "exposures": exposure_summary,
    }
    return diagnostics
