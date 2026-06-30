"""CSV loading and validation helpers."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable


REQUIRED_FACTOR_COLUMNS = {
    "date",
    "factor_return",
    "benchmark_return",
    "turnover",
    "ic",
    "rank_ic",
    "volatility_regime",
    "liquidity_regime",
}


def read_csv_records(path: str | Path) -> list[dict[str, str]]:
    csv_path = Path(path)
    if not csv_path.exists():
      raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"CSV file has no header: {csv_path}")
        return [dict(row) for row in reader]


def require_columns(rows: list[dict[str, str]], required: Iterable[str], source: str) -> None:
    if not rows:
        raise ValueError(f"{source} has no rows")
    available = set(rows[0].keys())
    missing = sorted(set(required) - available)
    if missing:
        raise ValueError(f"{source} missing required columns: {', '.join(missing)}")


def parse_float(value: str | None, field: str) -> float:
    if value is None or value == "":
        raise ValueError(f"Missing numeric value for {field}")
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"Invalid numeric value for {field}: {value}") from exc


def load_factor_records(path: str | Path) -> list[dict[str, object]]:
    rows = read_csv_records(path)
    require_columns(rows, REQUIRED_FACTOR_COLUMNS, "factor CSV")
    records: list[dict[str, object]] = []
    for row in rows:
        records.append(
            {
                "date": row["date"],
                "factor_return": parse_float(row["factor_return"], "factor_return"),
                "benchmark_return": parse_float(row["benchmark_return"], "benchmark_return"),
                "turnover": parse_float(row["turnover"], "turnover"),
                "ic": parse_float(row["ic"], "ic"),
                "rank_ic": parse_float(row["rank_ic"], "rank_ic"),
                "volatility_regime": row["volatility_regime"].strip().lower(),
                "liquidity_regime": row["liquidity_regime"].strip().lower(),
            }
        )
    return records


def load_exposure_records(path: str | Path | None) -> list[dict[str, object]]:
    if path is None:
        return []
    rows = read_csv_records(path)
    require_columns(rows, {"date"}, "exposure CSV")
    exposure_records: list[dict[str, object]] = []
    for row in rows:
        record: dict[str, object] = {"date": row["date"]}
        for key, value in row.items():
            if key == "date":
                continue
            record[key] = parse_float(value, key)
        exposure_records.append(record)
    return exposure_records
