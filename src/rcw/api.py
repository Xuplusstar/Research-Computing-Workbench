from __future__ import annotations

from pathlib import Path

from rcw.storage import WorkbenchStore


def create_app(database_path: str | Path = "outputs/rcw.sqlite"):
    try:
        from fastapi import FastAPI
    except ImportError as exc:
        raise RuntimeError("FastAPI is not installed. Install with: pip install .[api]") from exc

    app = FastAPI(title="Research Computing Workbench")
    store = WorkbenchStore(database_path)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/runs")
    def list_runs() -> list[dict[str, object]]:
        return store.list_runs()

    return app

