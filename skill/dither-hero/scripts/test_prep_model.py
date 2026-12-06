"""Tests for prep_model.py. Run: python -I -m unittest skill/scripts/test_prep_model.py"""
import os, subprocess, sys, tempfile, unittest
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "prep_model.py")


def run(src, out, *extra):
    return subprocess.run([sys.executable, "-I", SCRIPT, src, out, *extra], capture_output=True, text=True)


def load_tris(path):
    m = trimesh.load(path, force="mesh")
    return m, len(m.faces)


class PrepModel(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def test_decimates_recentres_and_normalises(self):
        # off-centre, non-uniform, ~410k triangles
        m = trimesh.creation.icosphere(subdivisions=7)
        m.apply_scale([3.0, 1.0, 2.0])
        m.apply_translation([40.0, -7.0, 12.0])
        src = os.path.join(self.d, "big.obj")
        m.export(src)
        self.assertGreater(len(m.faces), 300_000)
        out = os.path.join(self.d, "out.glb")
        r = run(src, out)
        self.assertEqual(r.returncode, 0, r.stderr)
        o, n = load_tris(out)
        self.assertLessEqual(n, 100_000)
        self.assertGreater(n, 20_000)
        ctr = (o.bounds[0] + o.bounds[1]) / 2
        self.assertTrue(np.allclose(ctr, 0, atol=1e-3), ctr)
        self.assertAlmostEqual(float((o.bounds[1] - o.bounds[0]).max()), 1.0, places=3)
        self.assertIn("triangles", r.stdout)

    def test_small_model_is_not_decimated(self):
        m = trimesh.creation.icosphere(subdivisions=4)  # 5120 tris
        src = os.path.join(self.d, "small.stl")
        m.export(src)
        out = os.path.join(self.d, "small.glb")
        r = run(src, out)
        self.assertEqual(r.returncode, 0, r.stderr)
        _, n = load_tris(out)
        self.assertEqual(n, 5120)

    def test_max_tris_flag(self):
        m = trimesh.creation.icosphere(subdivisions=6)  # 81920
        src = os.path.join(self.d, "mid.ply")
        m.export(src)
        out = os.path.join(self.d, "mid.glb")
        r = run(src, out, "--max-tris", "20000")
        self.assertEqual(r.returncode, 0, r.stderr)
        _, n = load_tris(out)
        self.assertLessEqual(n, 20000)

    def test_output_has_no_textures_or_materials_images(self):
        m = trimesh.creation.box()
        src = os.path.join(self.d, "b.glb")
        m.export(src)
        out = os.path.join(self.d, "b_out.glb")
        r = run(src, out)
        self.assertEqual(r.returncode, 0, r.stderr)
        scene = trimesh.load(out)
        for g in scene.geometry.values():
            self.assertFalse(hasattr(g.visual, "uv") and g.visual.uv is not None and len(g.visual.uv) > 0)

    def test_missing_file_fails_with_readable_message(self):
        r = run(os.path.join(self.d, "nope.glb"), os.path.join(self.d, "x.glb"))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("not found", r.stderr.lower())


if __name__ == "__main__":
    unittest.main()
