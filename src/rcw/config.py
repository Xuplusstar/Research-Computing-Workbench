from __future__ import annotations

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any


class ConfigError(ValueError):
    """Raised when a task configuration cannot be loaded or validated."""


def load_config(path: str | Path) -> dict[str, Any]:
    config_path = Path(path)
    if not config_path.exists():
        raise ConfigError(f"Config file does not exist: {config_path}")

    suffix = config_path.suffix.lower()
    text = config_path.read_text(encoding="utf-8")

    if suffix == ".json":
        data = json.loads(text)
    elif suffix in {".yaml", ".yml"}:
        data = _load_yaml(text, config_path)
    else:
        raise ConfigError("Config file must be .json, .yaml, or .yml")

    validate_config(data)
    return data


def validate_config(data: dict[str, Any]) -> None:
    if not isinstance(data, dict):
        raise ConfigError("Config root must be an object")
    if not data.get("task_name"):
        raise ConfigError("Config must include task_name")

    optics_config = data.get("optics")
    if optics_config is None:
        return
    if not isinstance(optics_config, dict):
        raise ConfigError("optics config must be an object")

    _validate_optics_config(optics_config)


def _load_yaml(text: str, path: Path) -> dict[str, Any]:
    try:
        import yaml  # type: ignore
    except ImportError as exc:
        raise ConfigError(
            f"YAML config requires PyYAML. Use JSON or install project dependencies. File: {path}"
        ) from exc

    data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise ConfigError("YAML config root must be a mapping")
    return data


def _validate_optics_config(config: dict[str, Any]) -> None:
    required_fields = ("focal_length_mm", "aperture_diameter_mm")
    positive_fields = ("focal_length_mm", "aperture_diameter_mm", "wavelength_nm")
    numeric_fields = positive_fields + ("field_angle_deg",)

    for field in required_fields:
        if field not in config:
            raise ConfigError(f"optics.{field} is required")

    for field in numeric_fields:
        if field in config:
            value = _require_number(f"optics.{field}", config[field])
            if field in positive_fields and value <= 0:
                raise ConfigError(f"optics.{field} must be positive")

    if "field_angle_deg" in config:
        field_angle = _require_number("optics.field_angle_deg", config["field_angle_deg"])
        if field_angle <= -90 or field_angle >= 90:
            raise ConfigError("optics.field_angle_deg must be greater than -90 and less than 90")

    if "spot_points_mm" in config:
        _validate_spot_points(config["spot_points_mm"])


def _validate_spot_points(value: Any) -> None:
    if not isinstance(value, list):
        raise ConfigError("optics.spot_points_mm must be a list of coordinate pairs")

    for index, point in enumerate(value):
        if not isinstance(point, Sequence) or isinstance(point, (str, bytes)) or len(point) != 2:
            raise ConfigError(f"optics.spot_points_mm[{index}] must contain exactly two numbers")
        _require_number(f"optics.spot_points_mm[{index}][0]", point[0])
        _require_number(f"optics.spot_points_mm[{index}][1]", point[1])


def _require_number(name: str, value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ConfigError(f"{name} must be a number")
    return float(value)
