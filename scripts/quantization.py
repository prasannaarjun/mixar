from __future__ import annotations
import numpy as np
from typing import Tuple

def quantize_01(vertices_norm01: np.ndarray, n_bins: int = 1024) -> np.ndarray:
    v = np.clip(vertices_norm01, 0.0, 1.0)
    q = np.floor(v * (n_bins - 1)).astype(np.int32)
    return q

def dequantize_01(q: np.ndarray, n_bins: int = 1024) -> np.ndarray:
    return q.astype(np.float64) / (n_bins - 1)

def save_quantized_mesh(vertices: np.ndarray, faces: np.ndarray, path: str):
    """Save quantized vertices and faces to an .obj or .ply file."""
    import numpy as np
    from pathlib import Path

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for v in vertices:
            f.write(f"v {v[0]} {v[1]} {v[2]}\n")
        if faces is not None:
            for tri in faces:
                f.write(f"f {tri[0]+1} {tri[1]+1} {tri[2]+1}\n")
