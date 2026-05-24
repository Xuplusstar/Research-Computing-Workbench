from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator


class WorkbenchStore:
    def __init__(self, database_path: str | Path) -> None:
        self.database_path = Path(database_path)
        self._init_schema()

    def start_run(
        self,
        task_name: str,
        config: dict[str, Any],
        output_dir: Path,
        started_at: datetime,
    ) -> int:
        with self._connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO runs (task_name, status, started_at, config_json, output_dir)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    task_name,
                    "running",
                    started_at.isoformat(),
                    json.dumps(config, ensure_ascii=False, sort_keys=True),
                    str(output_dir),
                ),
            )
            return int(cursor.lastrowid)

    def finish_run(
        self,
        run_id: int,
        status: str,
        summary: dict[str, Any],
        finished_at: datetime,
    ) -> None:
        with self._connection() as conn:
            conn.execute(
                """
                UPDATE runs
                SET status = ?, finished_at = ?, summary_json = ?
                WHERE id = ?
                """,
                (
                    status,
                    finished_at.isoformat(),
                    json.dumps(summary, ensure_ascii=False, sort_keys=True),
                    run_id,
                ),
            )

    def add_artifact(
        self,
        run_id: int,
        kind: str,
        path: str | Path,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        with self._connection() as conn:
            conn.execute(
                """
                INSERT INTO artifacts (run_id, kind, path, metadata_json)
                VALUES (?, ?, ?, ?)
                """,
                (
                    run_id,
                    kind,
                    str(path),
                    json.dumps(metadata or {}, ensure_ascii=False, sort_keys=True),
                ),
            )

    def list_runs(self) -> list[dict[str, Any]]:
        with self._connection() as conn:
            rows = conn.execute(
                """
                SELECT id, task_name, status, started_at, finished_at, output_dir, summary_json
                FROM runs
                ORDER BY id DESC
                """
            ).fetchall()
        return [dict(row) for row in rows]

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.database_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_schema(self) -> None:
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_name TEXT NOT NULL,
                    status TEXT NOT NULL,
                    started_at TEXT NOT NULL,
                    finished_at TEXT,
                    config_json TEXT NOT NULL,
                    output_dir TEXT NOT NULL,
                    summary_json TEXT
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS artifacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    run_id INTEGER NOT NULL,
                    kind TEXT NOT NULL,
                    path TEXT NOT NULL,
                    metadata_json TEXT NOT NULL,
                    FOREIGN KEY (run_id) REFERENCES runs(id)
                )
                """
            )
