"""Markdown report rendering."""

from __future__ import annotations

from typing import Any


def _pct(value: float) -> str:
    return f"{value * 100:.2f}%"


def _num(value: float) -> str:
    return f"{value:.4f}"


def _status_note(status: str) -> str:
    notes = {
        "validated_candidate": "Healthy research candidate. Still requires human review before production.",
        "needs_review": "Promising but requires deeper diagnostics and human review.",
        "retire_or_research_further": "Current form has material failure signals. Retire or redesign before further use.",
    }
    return notes.get(status, "Unknown status.")


def render_report(diagnostics: dict[str, Any], title: str = "Alpha Health Report") -> str:
    summary = diagnostics["summary"]
    lines = [
        f"# {title}",
        "",
        "This report is generated from sanitized research inputs. It is not a production trading claim.",
        "",
        "## 1. Summary",
        "",
        f"- Period: `{summary['start_date']}` to `{summary['end_date']}`",
        f"- Observations: `{summary['observations']}`",
        f"- Status: `{diagnostics['status']}`",
        f"- Status note: {_status_note(diagnostics['status'])}",
        "",
        "## 2. Performance Diagnostics",
        "",
        f"- Cumulative return: `{_pct(summary['cumulative_return'])}`",
        f"- Active return vs benchmark: `{_pct(summary['active_return'])}`",
        f"- Annualized Sharpe: `{_num(summary['sharpe'])}`",
        f"- Max drawdown: `{_pct(summary['max_drawdown'])}`",
        f"- Average turnover: `{_pct(summary['avg_turnover'])}`",
        "",
        "## 3. IC Diagnostics",
        "",
        f"- Average IC: `{_num(summary['avg_ic'])}`",
        f"- IC IR: `{_num(summary['ic_ir'])}`",
        f"- Average Rank IC: `{_num(summary['avg_rank_ic'])}`",
        f"- Rank IC IR: `{_num(summary['rank_ic_ir'])}`",
        "",
        "## 4. Flags",
        "",
    ]

    if diagnostics["flags"]:
        lines.extend(f"- `{flag}`" for flag in diagnostics["flags"])
    else:
        lines.append("- No major diagnostic flags under the current thresholds.")

    lines.extend(["", "## 5. Regime Diagnostics", "", "### Volatility Regimes", ""])
    for regime, stats in diagnostics["volatility_regimes"].items():
        lines.append(
            f"- `{regime}`: count `{stats['count']}`, avg return `{_pct(stats['avg_return'])}`, "
            f"Sharpe `{_num(stats['sharpe'])}`"
        )

    lines.extend(["", "### Liquidity Regimes", ""])
    for regime, stats in diagnostics["liquidity_regimes"].items():
        lines.append(
            f"- `{regime}`: count `{stats['count']}`, avg return `{_pct(stats['avg_return'])}`, "
            f"Sharpe `{_num(stats['sharpe'])}`"
        )

    lines.extend(["", "## 6. Exposure Diagnostics", ""])
    exposure = diagnostics["exposures"]
    if not exposure["available"]:
        lines.append("- Exposure file not provided.")
    else:
        for column, stats in exposure["summary"].items():
            lines.append(
                f"- `{column}`: avg abs `{_num(stats['avg_abs'])}`, "
                f"max abs `{_num(stats['max_abs'])}`, drift `{_num(stats['drift'])}`"
            )

    lines.extend(
        [
            "",
            "## 7. Human Review Checklist",
            "",
            "- Does the signal have a clear economic or behavioral intuition?",
            "- Are data timestamps aligned without lookahead bias?",
            "- Does turnover survive realistic transaction cost assumptions?",
            "- Are regime weaknesses explainable and manageable?",
            "- Should this candidate be kept, modified, paused, or retired?",
        ]
    )
    return "\n".join(lines) + "\n"
