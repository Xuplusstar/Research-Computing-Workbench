from __future__ import annotations

from pathlib import Path
from typing import Any


def write_markdown_report(path: str | Path, summary: dict[str, Any]) -> None:
    report_path = Path(path)
    metrics = summary.get("metrics", {})
    lines = [
        f"# {summary.get('task_name', 'Research Computing Run')}",
        "",
        f"Status: `{summary.get('status', 'unknown')}`",
        "",
        f"Started: `{summary.get('started_at', '')}`",
        f"Finished: `{summary.get('finished_at', '')}`",
        "",
    ]

    description = summary.get("description")
    if description:
        lines.extend(["## Description", "", str(description), ""])

    lines.extend(["## Metrics", ""])
    if metrics:
        for key, value in metrics.items():
            lines.append(f"- `{key}`: {value}")
    else:
        lines.append("- No metrics were produced.")

    lines.append("")
    report_path.write_text("\n".join(lines), encoding="utf-8")

