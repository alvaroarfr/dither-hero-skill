#!/usr/bin/env python3
"""Prepare a 3D model for the dither-hero template.

    python prep_model.py <input> <output.glb> [--max-tris 100000]

Reads GLB/GLTF/OBJ/STL/PLY/OFF (and FBX if trimesh can), merges all meshes into one,
drops textures and materials, decimates to --max-tris if needed, recentres on the
bounding-box centre and scales so the longest side is 1. Prints what it did.

Needs: pip install trimesh numpy fast-simplification
"""
import argparse
import os
import sys


def die(msg):
    print("prep_model: " + msg, file=sys.stderr)
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--max-tris", type=int, default=100_000, help="decimate above this many triangles (default 100000)")
    a = ap.parse_args()

    if not os.path.isfile(a.input):
        die("input file not found: " + a.input)

    try:
        import numpy as np
        import trimesh
    except ImportError:
        die("missing packages. Run: pip install trimesh numpy fast-simplification")

    try:
        loaded = trimesh.load(a.input, force="scene" if a.input.lower().endswith((".glb", ".gltf")) else None)
    except Exception as e:  # noqa: BLE001
        die("could not read %s (%s). Convert it to GLB/OBJ first." % (a.input, e))

    if isinstance(loaded, trimesh.Scene):
        # bake node transforms, then merge every mesh
        parts = [g for g in loaded.dump() if isinstance(g, trimesh.Trimesh) and len(g.faces)]
        if not parts:
            die("no triangle meshes found in " + a.input)
        mesh = trimesh.util.concatenate(parts) if len(parts) > 1 else parts[0]
    elif isinstance(loaded, trimesh.Trimesh):
        mesh = loaded
    else:
        die("input has no triangle mesh (point cloud or path?)")

    # geometry only: no textures, colours or materials
    mesh = trimesh.Trimesh(vertices=mesh.vertices.copy(), faces=mesh.faces.copy(), process=False)
    mesh.merge_vertices()
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.remove_unreferenced_vertices()

    tris_in = len(mesh.faces)
    bb = mesh.bounds
    print("input      : %s" % os.path.basename(a.input))
    print("triangles  : %d" % tris_in)
    print("bbox size  : %s" % np.round(bb[1] - bb[0], 4).tolist())
    print("bbox centre: %s" % np.round((bb[0] + bb[1]) / 2, 4).tolist())

    if tris_in > a.max_tris:
        try:
            mesh = mesh.simplify_quadric_decimation(face_count=a.max_tris)
        except Exception as e:  # noqa: BLE001
            die("decimation failed (%s). Run: pip install fast-simplification" % e)
        print("decimated  : %d -> %d triangles" % (tris_in, len(mesh.faces)))
    elif tris_in < 20_000:
        print("note       : only %d triangles; the dither will show facets. 20k or more reads best." % tris_in)

    mesh.vertices = mesh.vertices - (mesh.bounds[0] + mesh.bounds[1]) / 2
    ext = float((mesh.bounds[1] - mesh.bounds[0]).max())
    if ext <= 0:
        die("model has zero size")
    mesh.vertices = mesh.vertices / ext
    mesh.fix_normals()

    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    mesh.export(a.output)
    size = os.path.getsize(a.output)
    b2 = mesh.bounds
    print("output     : %s (%.1f MB)" % (a.output, size / 1e6))
    print("triangles  : %d (final)" % len(mesh.faces))
    print("bbox size  : %s" % np.round(b2[1] - b2[0], 4).tolist())
    if tris_in > 0 and len(mesh.faces) < 1000:
        print("warning    : fewer than 1000 triangles left", file=sys.stderr)


if __name__ == "__main__":
    main()
