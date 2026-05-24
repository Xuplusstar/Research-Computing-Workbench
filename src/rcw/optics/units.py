from __future__ import annotations

import math


def mm_to_m(value_mm: float) -> float:
    return value_mm * 1e-3


def nm_to_mm(value_nm: float) -> float:
    return value_nm * 1e-6


def mm_to_um(value_mm: float) -> float:
    return value_mm * 1e3


def deg_to_rad(value_deg: float) -> float:
    return math.radians(value_deg)

