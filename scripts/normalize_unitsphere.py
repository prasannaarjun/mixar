from __future__ import annotations
import numpy as np
from typing import Tuple, Dict

def unitsphere_normalize(vertices: np.ndarray) -> Tuple[np.ndarray, Dict[str, np.ndarray]]:
    v = np.asarray(vertices, dtype=np.float64)
    center = v.mean(axis=0)
    v_centered = v - center
    radius = np.linalg.norm(v_centered, axis=1).max()
    if radius == 0.0:
        radius = 1.0
    v_norm = v_centered / radius
    ctx = {"center": center, "radius": radius}
    return v_norm, ctx

def unitsphere_denormalize(v_norm: np.ndarray, ctx: Dict[str, np.ndarray]) -> np.ndarray:
    center, radius = ctx["center"], ctx["radius"]
    return v_norm * radius + center
