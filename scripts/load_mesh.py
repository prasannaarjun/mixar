from __future__ import annotations
import numpy as np
from pathlib import Path
from typing import Dict, Any, Optional
from .utils import get_logger

logger = get_logger(__name__)

def _try_import_trimesh():
    try:
        import trimesh
        return trimesh
    except Exception as e:
        logger.info("trimesh import failed or unavailable, falling back to open3d if possible.")
        return None

def _try_import_open3d():
    try:
        import open3d as o3d
        return o3d
    except Exception:
        return None

def load_mesh(path: str) -> Any:
    """Load a mesh from a .obj (or any format supported) using trimesh; fallback to open3d.
    Returns a backend-specific mesh object.
    """
    p = Path(path)
    tri = _try_import_trimesh()
    if tri is not None:
        mesh = tri.load(str(p), force='mesh')
        if mesh.is_empty:
            raise ValueError(f"Loaded mesh is empty: {path}")
        return mesh
    o3d = _try_import_open3d()
    if o3d is None:
        raise ImportError("Neither trimesh nor open3d is available. Install at least one.")
    mesh = o3d.io.read_triangle_mesh(p)
    if mesh.is_empty():
        raise ValueError(f"Loaded mesh is empty: {p}")
    return mesh

def get_vertices(mesh: Any) -> np.ndarray:
    """Extract Nx3 vertex array from a trimesh or open3d mesh."""
    import numpy as np
    if not hasattr(mesh, "vertices"):
        raise TypeError("Unsupported mesh type for vertex extraction.")
    v = np.asarray(mesh.vertices, dtype=np.float64)
    if v.ndim != 2 or v.shape[1] != 3:
        raise ValueError("Vertices array must be Nx3.")
    return v

def get_faces(mesh: Any) -> Optional[np.ndarray]:
    # Trimesh-style faces
    if hasattr(mesh, "faces"):
        return np.asarray(mesh.faces, dtype=np.int64)
    # Open3D-style triangles
    if hasattr(mesh, "triangles"):
        return np.asarray(mesh.triangles, dtype=np.int64)
    return None

def compute_stats(vertices: np.ndarray) -> Dict[str, Any]:
    vertices = np.asarray(vertices, dtype=np.float64)
    if vertices.ndim != 2 or vertices.shape[1] != 3:
        raise ValueError("vertices must be an Nx3 array.")
    n = vertices.shape[0]
    vmin = vertices.min(axis=0)
    vmax = vertices.max(axis=0)
    vmean = vertices.mean(axis=0)
    vstd = vertices.std(axis=0, ddof=0)
    return {
        "num_vertices": int(n),
        "min": vmin,
        "max": vmax,
        "mean": vmean,
        "std": vstd,
    }

def format_stats(stats: Dict[str, Any]) -> str:
    def vec_str(name, vec):
        return f"{name}: [{vec[0]:.6f}, {vec[1]:.6f}, {vec[2]:.6f}]"
    lines = [
        f"Number of vertices: {stats['num_vertices']}",
        vec_str("Min", stats["min"]),
        vec_str("Max", stats["max"]),
        vec_str("Mean", stats["mean"]),
        vec_str("Std", stats["std"]),
    ]
    return "\n".join(lines)

def visualize_vertices(vertices: np.ndarray, faces: Optional[np.ndarray], save_path: str, title: str = "Original Mesh") -> str:
    """
    Visualize a mesh using Open3D.
    - Displays the mesh interactively (if environment supports GUI).
    - Saves a rendered snapshot to `save_path`.
    """
    import open3d as o3d
    import numpy as np
    from pathlib import Path

    v = np.asarray(vertices, dtype=np.float64)

    # Construct an Open3D mesh
    mesh = o3d.geometry.TriangleMesh()
    mesh.vertices = o3d.utility.Vector3dVector(v)
    if faces is not None and len(faces) > 0:
        mesh.triangles = o3d.utility.Vector3iVector(faces)
    mesh.compute_vertex_normals()

    # Visualizer (offscreen by default)
    vis = o3d.visualization.Visualizer()
    vis.create_window(visible=False, window_name=title)
    vis.add_geometry(mesh)
    render = vis.get_render_option()
    render.background_color = np.array([1.0, 1.0, 1.0])
    render.mesh_show_back_face = True
    vis.poll_events()
    vis.update_renderer()

    # Ensure save path exists
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    vis.capture_screen_image(save_path)
    vis.destroy_window()

    print(f"[Open3D] Visualization saved to: {save_path}")
    return save_path
