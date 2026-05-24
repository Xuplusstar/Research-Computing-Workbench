from __future__ import annotations

import math


def thin_lens_image_distance_mm(focal_length_mm: float, object_distance_mm: float) -> float:
    _require_positive("focal_length_mm", focal_length_mm)
    _require_positive("object_distance_mm", object_distance_mm)
    if math.isclose(object_distance_mm, focal_length_mm, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError("object_distance_mm must not equal focal_length_mm")

    return 1.0 / ((1.0 / focal_length_mm) - (1.0 / object_distance_mm))


def thin_lens_magnification(object_distance_mm: float, image_distance_mm: float) -> float:
    _require_positive("object_distance_mm", object_distance_mm)
    return -image_distance_mm / object_distance_mm


def _require_positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be positive")
