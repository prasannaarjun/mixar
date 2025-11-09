from __future__ import annotations
import numpy as np
from typing import Tuple, Dict

def minmax_normalize(vertices: np.ndarray) -> Tuple[np.ndarray, Dict[str, np.ndarray]]:
    v = np.asarray(vertices, dtype=np.float64)
    vmin = v.min(axis=0)
    vmax = v.max(axis=0)
    scale = (vmax - vmin)
    scale[scale == 0.0] = 1.0
    v_norm = (v - vmin) / scale
    ctx = {"vmin": vmin, "vmax": vmax}
    return v_norm, ctx

def minmax_denormalize(v_norm: np.ndarray, ctx: Dict[str, np.ndarray]) -> np.ndarray:
    vmin, vmax = ctx["vmin"], ctx["vmax"]
    scale = (vmax - vmin)
    scale[scale == 0.0] = 1.0
    return v_norm * scale + vmin
