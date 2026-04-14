#!/usr/bin/env python3
"""Aggregate benchmark JSON artifacts into paper-friendly summary tables.

Usage:
    python bench/aggregate_results.py bench/results/*.json
    python bench/aggregate_results.py bench/results/*.json --format json
"""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path


def load_results(paths: list[str]) -> list[dict]:
    rows: list[dict] = []
    for raw_path in paths:
        payload = json.loads(Path(raw_path).read_text(encoding="utf-8"))
        for row in payload.get("results", []):
            row = dict(row)
            row["artifact_path"] = raw_path
            row["platform_label"] = (
                f"{payload.get('platform', 'unknown')} ({payload.get('memory_gb', '?')}GB)"
            )
            rows.append(row)
    return rows


def summarize(rows: list[dict]) -> dict:
    if not rows:
        return {
            "num_artifacts": 0,
            "num_runs": 0,
            "mape_pct": None,
            "median_abs_error_pct": None,
            "max_abs_error_pct": None,
        }

    abs_errors = [float(row["error_pct"]) for row in rows]
    return {
        "num_artifacts": len({row["artifact_path"] for row in rows}),
        "num_runs": len(rows),
        "mape_pct": round(statistics.mean(abs_errors), 2),
        "median_abs_error_pct": round(statistics.median(abs_errors), 2),
        "max_abs_error_pct": round(max(abs_errors), 2),
    }


def print_markdown(rows: list[dict], summary: dict) -> None:
    print("## Benchmark Summary\n")
    print(f"- Artifacts: {summary['num_artifacts']}")
    print(f"- Runs: {summary['num_runs']}")
    print(f"- Mean absolute percent error: {summary['mape_pct']}%")
    print(f"- Median absolute percent error: {summary['median_abs_error_pct']}%")
    print(f"- Max absolute percent error: {summary['max_abs_error_pct']}%\n")

    if not rows:
        print("(no runs found)")
        return

    print("| Platform | Model | Batch | Seq | Rank | Estimated MB | Actual MB | Abs. Error |")
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    for row in rows:
        print(
            f"| {row['platform_label']} | {row['model'].split('/')[-1]} | "
            f"{row['batch_size']} | {row['seq_length']} | {row['lora_rank']} | "
            f"{row['estimated_mb']} | {row['actual_mb']} | {row['error_pct']}% |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Aggregate benchmark artifacts")
    parser.add_argument("paths", nargs="+", help="Benchmark JSON artifact paths")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format.",
    )
    args = parser.parse_args()

    rows = load_results(args.paths)
    summary = summarize(rows)

    if args.format == "json":
        print(json.dumps({"summary": summary, "rows": rows}, indent=2))
    else:
        print_markdown(rows, summary)


if __name__ == "__main__":
    main()
