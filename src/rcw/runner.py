from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from rcw.config import validate_config
from rcw.optics.geometry import summarize_basic_geometry
from rcw.report import write_markdown_report
from rcw.storage import WorkbenchStore


@dataclass(frozen=True)
class RunResult:
    run_id: int
    output_dir: Path
    summary: dict[str, Any]


def run_task(config: dict[str, Any], base_dir: Path | None = None) -> RunResult:
    validate_config(config)

    root = base_dir or Path.cwd()
    output_dir = _resolve_path(root, config.get("output_dir", "outputs/latest"))
    database_path = _resolve_path(root, config.get("database_path", "outputs/rcw.sqlite"))

    output_dir.mkdir(parents=True, exist_ok=True)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    started_at = datetime.now(timezone.utc)
    task_name = str(config["task_name"])

    store = WorkbenchStore(database_path)
    run_id = store.start_run(
        task_name=task_name,
        config=config,
        output_dir=output_dir,
        started_at=started_at,
    )

    try:
        metrics = _compute_metrics(config)
        finished_at = datetime.now(timezone.utc)
        summary = {
            "task_name": task_name,
            "description": config.get("description", ""),
            "status": "completed",
            "started_at": started_at.isoformat(),
            "finished_at": finished_at.isoformat(),
            "metrics": metrics,
        }

        summary_path = output_dir / "summary.json"
        summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        report_path = output_dir / "report.md"
        write_markdown_report(report_path, summary)

        store.add_artifact(run_id, "summary", summary_path, {"format": "json"})
        store.add_artifact(run_id, "report", report_path, {"format": "markdown"})
        store.finish_run(run_id, "completed", summary, finished_at)
        return RunResult(run_id=run_id, output_dir=output_dir, summary=summary)
    except Exception:
        store.finish_run(run_id, "failed", {"error": "Task failed before completion"}, datetime.now(timezone.utc))
        raise


def _compute_metrics(config: dict[str, Any]) -> dict[str, Any]:
    optics_config = config.get("optics")
    if optics_config is None:
        return {}
    if not isinstance(optics_config, dict):
        raise ValueError("optics config must be an object")
    return summarize_basic_geometry(optics_config)


def _resolve_path(root: Path, value: str | Path) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return root / path
