"""Procedural signet ring (own geometry, no licence). Run: python -I make_ring.py source/ring.obj"""
import sys
import numpy as np
import trimesh

def lathe_band(n_theta=480, n_prof=96):
    # band around the z axis; cross-section is a superellipse whose width grows toward the top (theta = 90 deg)
    th = np.linspace(0, 2 * np.pi, n_theta, endpoint=False)
    ph = np.linspace(0, 2 * np.pi, n_prof, endpoint=False)
    T, P = np.meshgrid(th, ph, indexing="ij")
    up = np.maximum(0, np.sin(T)) ** 2.2             # 1 at the top of the finger, 0 underneath
    width = 0.12 + 0.20 * up                          # half-width along z
    thick = 0.055 + 0.035 * up                        # half-thickness (radial)
    rmid = 0.40
    e = 4.0                                           # squareness of the section
    c, s = np.cos(P), np.sin(P)
    zz = width * np.sign(c) * np.abs(c) ** (2 / e)
    rr = rmid + thick * np.sign(s) * np.abs(s) ** (2 / e)
    x, y, z = rr * np.cos(T), rr * np.sin(T), zz
    V = np.stack([x, y, z], -1).reshape(-1, 3)
    idx = np.arange(n_theta * n_prof).reshape(n_theta, n_prof)
    a, b = idx, np.roll(idx, -1, 0)
    c_, d = np.roll(idx, -1, 1), np.roll(np.roll(idx, -1, 0), -1, 1)
    F = np.concatenate([np.stack([a, b, d], -1).reshape(-1, 3), np.stack([a, d, c_], -1).reshape(-1, 3)])
    return trimesh.Trimesh(V, F, process=False)

def bezel(n=160, rings=14):
    # raised oval plate with a rounded edge, face pointing +y
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rx, rz = 0.27, 0.205
    y0, y1 = 0.405, 0.575
    V, rows = [], []
    prof = []  # (inset 0..1, y)
    for i in range(rings):                       # side wall rising, then rounded shoulder, then flat face
        t = i / (rings - 1)
        ang = t * np.pi / 2
        inset = 1 - 0.10 * (1 - np.cos(ang)) * 0 - 0.07 * np.sin(ang) ** 2
        prof.append((1 - 0.07 * np.sin(ang) ** 1.0, y0 + (y1 - y0 - 0.02) * np.sin(ang) ** 0.6 * 0 + (y1 - y0) * t ** 0.8 * 0.9))
    prof = [(1.0, y0), (1.0, y0 + 0.07), (0.995, y0 + 0.11), (0.97, y0 + 0.14), (0.93, y0 + 0.16), (0.88, y1 - 0.004), (0.80, y1)]
    # raised inner field (the engraving plane): small step
    prof += [(0.76, y1), (0.74, y1 - 0.012), (0.70, y1 - 0.012), (0.0, y1 - 0.012)]
    for ins, y in prof:
        for t in th:
            V.append([rx * ins * np.cos(t), y, rz * ins * np.sin(t)])
    V = np.array(V)
    R = len(prof)
    idx = np.arange(R * n).reshape(R, n)
    F = []
    for r in range(R - 1):
        a, b = idx[r], idx[r + 1]
        a2, b2 = np.roll(a, -1), np.roll(b, -1)
        F += list(np.stack([a, a2, b2], -1)) + list(np.stack([a, b2, b], -1))
    return trimesh.Trimesh(V, np.array(F), process=False)

def engraved_cross():
    # a shallow raised monogram diamond on the face
    d = trimesh.creation.box(extents=[0.20, 0.014, 0.20])
    d.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 4, [0, 1, 0]))
    d.apply_translation([0, 0.565, 0])
    return d

if __name__ == "__main__":
    out = sys.argv[1]
    m = trimesh.util.concatenate([lathe_band(), bezel(), engraved_cross()])
    # tilt so the face turns toward the viewer: hole axis stays near z, face leans to +z
    m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(52), [1, 0, 0]))
    m.export(out)
    print(out, len(m.faces), "triangles")
