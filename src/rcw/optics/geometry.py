from __future__ import annotations

import math
from typing import Any, Iterable, Sequence

from rcw.optics.units import deg_to_rad, mm_to_um, nm_to_mm


def f_number(focal_length_mm: float, aperture_diameter_mm: float) -> float:
    _require_positive("focal_length_mm", focal_length_mm)
    _require_positive("aperture_diameter_mm", aperture_diameter_mm)
    return focal_length_mm / aperture_diameter_mm


def numerical_aperture_from_f_number(f_number_value: float) -> float:
    _require_positive("f_number", f_number_value)
    return 1.0 / (2.0 * f_number_value)


def field_height_mm(focal_length_mm: float, field_angle_deg: float) -> float:
    _require_positive("focal_length_mm", focal_length_mm)
    return focal_length_mm * math.tan(deg_to_rad(field_angle_deg))


def airy_radius_um(wavelength_nm: float, f_number_value: float) -> float:
    _require_positive("wavelength_nm", wavelength_nm)
    _require_positive("f_number", f_number_value)
    radius_mm = 1.22 * nm_to_mm(wavelength_nm) * f_number_value
    return mm_to_um(radius_mm)


def rms_spot_radius_mm(points_mm: Iterable[Sequence[float]]) -> float:
    points = list(points_mm)
    if not points:
        raise ValueError("spot_points_mm must not be empty")

    radii_squared = []
    for index, point in enumerate(points):
        if len(point) != 2:
            raise ValueError(f"spot point at index {index} must have exactly 2 coordinates")
        x_mm, y_mm = float(point[0]), float(point[1])
        radii_squared.append(x_mm * x_mm + y_mm * y_mm)

    return math.sqrt(sum(radii_squared) / len(radii_squared))


def summarize_basic_geometry(config: dict[str, Any]) -> dict[str, float]:
    focal_length = float(config["focal_length_mm"])
    aperture = float(config["aperture_diameter_mm"])
    field_angle = float(config.get("field_angle_deg", 0.0))
    wavelength = float(config.get("wavelength_nm", 550.0))

    fno = f_number(focal_length, aperture)
    metrics = {
        "f_number": round(fno, 6),
        "numerical_aperture_paraxial": round(numerical_aperture_from_f_number(fno), 6),
        "field_height_mm": round(field_height_mm(focal_length, field_angle), 6),
        "airy_radius_um": round(airy_radius_um(wavelength, fno), 6),
    }

    spot_points = config.get("spot_points_mm")
    if spot_points is not None:
        metrics["rms_spot_radius_mm"] = round(rms_spot_radius_mm(spot_points), 6)

    return metrics


def _require_positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be positive")

