from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ZemaxRunRequest:
    design_path: Path
    output_dir: Path
    variables: dict[str, float]


class ZemaxAdapter:
    """Placeholder adapter for future Zemax ZOS-API automation.

    This class intentionally does not import ZOS-API at module import time.
    Zemax automation depends on a Windows machine with OpticStudio and the
    official API configured, so the adapter should fail with an actionable
    message when used outside that environment.
    """

    def run_analysis(self, request: ZemaxRunRequest) -> dict[str, Any]:
        raise RuntimeError(
            "Zemax ZOS-API integration is not configured yet. "
            "Use this adapter boundary to add OpticStudio-specific code on a licensed Windows machine."
        )

