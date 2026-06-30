"""Command-line interface for Alpha Diagnostics Harness."""

from __future__ import annotations

import argparse
from pathlib import Path

from alpha_diagnostics.data import load_exposure_records, load_factor_records
from alpha_diagnostics.diagnostics import diagnose_alpha
from alpha_diagnostics.report import render_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate an Alpha Health Report.")
    parser.add_argument("factor_csv", help="Path to factor return CSV.")
    parser.add_argument("--exposures", help="Optional path to exposure CSV.")
    parser.add_argument("--out", default="reports/alpha_health_report.md", help="Output Markdown path.")
    parser.add_argument("--title", default="Alpha Health Report", help="Report title.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    factor_records = load_factor_records(args.factor_csv)
    exposure_records = load_exposure_records(args.exposures)
    diagnostics = diagnose_alpha(factor_records, exposure_records)
    report = render_report(diagnostics, args.title)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report, encoding="utf-8")
    print(f"Wrote report: {out_path}")
    print(f"Status: {diagnostics['status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
