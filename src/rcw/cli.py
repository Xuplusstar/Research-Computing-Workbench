from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from rcw.config import ConfigError, load_config
from rcw.runner import run_task
from rcw.storage import WorkbenchStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rcw",
        description="Research Computing Workbench command line interface.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run a research computing task config.")
    run_parser.add_argument("config", help="Path to a JSON or YAML config file.")
    run_parser.add_argument(
        "--output-dir",
        help="Override output directory from the config.",
    )

    runs_parser = subparsers.add_parser("runs", help="List SQLite run history.")
    runs_parser.add_argument(
        "--database",
        default="outputs/rcw.sqlite",
        help="Path to the RCW SQLite database.",
    )
    runs_parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Maximum number of runs to show.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "run":
            config = load_config(args.config)
            if args.output_dir:
                config["output_dir"] = args.output_dir
            result = run_task(config, base_dir=Path(args.config).resolve().parent.parent)
            print(json.dumps(result.summary, ensure_ascii=False, indent=2))
            return 0
        if args.command == "runs":
            if args.limit <= 0:
                raise ValueError("--limit must be positive")
            database_path = Path(args.database)
            if not database_path.exists():
                raise FileNotFoundError(f"Run database does not exist: {database_path}")
            runs = WorkbenchStore(database_path).list_runs()[: args.limit]
            _print_runs(runs)
            return 0
    except (ConfigError, ValueError, OSError) as exc:
        print(f"rcw error: {exc}", file=sys.stderr)
        return 2

    parser.error(f"Unknown command: {args.command}")
    return 2


def _print_runs(runs: list[dict[str, object]]) -> None:
    if not runs:
        print("No runs found.")
        return

    print("ID  STATUS     STARTED_AT                  TASK_NAME")
    for run in runs:
        print(
            f"{run['id']:<3} {run['status']:<10} "
            f"{str(run['started_at'])[:25]:<25} {run['task_name']}"
        )


if __name__ == "__main__":
    raise SystemExit(main())
