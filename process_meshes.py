#!/usr/bin/env python3
"""CLI to print basic stats and snapshot a visualization for all meshes in root/meshes.

Usage:
    python process_meshes.py
"""
import os
from pathlib import Path
from scripts.load_mesh import load_mesh, get_vertices, get_faces, compute_stats, format_stats, visualize_vertices
from scripts.utils import output_path, safe_stem

ROOT = Path(__file__).parent

def main():
    meshes_dir = ROOT / "meshes"
    out_dir = ROOT / "outputs"
    out_dir.mkdir(exist_ok=True, parents=True)

    mesh_files = sorted([p for p in meshes_dir.glob("**/*") if p.suffix.lower() in {".obj", ".ply"}])
    if not mesh_files:
        # make a demo cube for convenience
        from scripts.load_mesh import save_demo_cube_obj
        demo = meshes_dir / "demo_cube.obj"
        save_demo_cube_obj(str(demo))
        mesh_files = [demo]

    for mp in mesh_files:
        m = load_mesh(str(mp))
        V = get_vertices(m)
        F = get_faces(m)
        stats = compute_stats(V)
        print(f"--- {mp.name} ---")
        print(format_stats(stats))
        snap_path = output_path(str(ROOT), f"original_{safe_stem(str(mp))}.png")
        visualize_vertices(V, F, snap_path, title=f"Original: {mp.name}")
        print(f"Saved visualization -> {snap_path}\n")

if __name__ == "__main__":
    main()
