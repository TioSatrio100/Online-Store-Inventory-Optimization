import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from src.cli import main
from src.model import DEFAULTS, best_q, cost, lower_s
from src.solver import broken_lines, solve

INPUT = Path(__file__).resolve().parents[1] / "data" / "input.json"


class SolverTest(unittest.TestCase):
    def test_manual_example(self):
        self.assertAlmostEqual(cost(300, 120, DEFAULTS), 54299, delta=2)

    def test_matches_brute_force(self):
        lo = lower_s(DEFAULTS)
        grid = (lo + i * 0.01 for i in range(int((200 - lo) / 0.01) + 1))
        brute = min(cost(best_q(s, DEFAULTS), s, DEFAULTS) for s in grid)
        self.assertAlmostEqual(solve({})["F"], brute, delta=1)

    def test_reference_values(self):
        r = solve({})
        self.assertAlmostEqual(r["s"], 120.53, delta=0.05)
        self.assertAlmostEqual(r["Q"], 379.47, delta=0.05)
        self.assertEqual((r["s_int"], r["Q_int"]), (121, 379))

    def test_constraints(self):
        r = solve({})
        self.assertTrue(r["warehouse_ok"] and r["service_ok"] and r["converged"])

    def test_guaranteed(self):
        r = solve({"approach": "guaranteed"})
        self.assertGreaterEqual(r["s"], 150)
        self.assertGreater(r["F"], solve({})["F"])

    def test_sensitivity_table(self):
        for h, p, s, q, f in [(50, 200, 121.6, 378.4, 39916), (200, 200, 118.8, 335.6, 70878),
                              (100, 100, 118.4, 381.6, 50061), (100, 400, 123.8, 376.2, 50815)]:
            r = solve({"h": h, "p": p, "lipschitz": 500})
            self.assertAlmostEqual(r["s"], s, delta=0.1)
            self.assertAlmostEqual(r["Q"], q, delta=0.2)
            self.assertAlmostEqual(r["F"], f, delta=2)

    def test_broken_lines_parabola(self):
        x, _, converged = broken_lines(lambda v: (v - 2) ** 2, 0, 5, 10, 1e-3, 1000)
        self.assertTrue(converged)
        self.assertAlmostEqual(x, 2, delta=0.05)

    def test_bad_input(self):
        for bad in ({"K": -1}, {"V": 50}, {"x": 1}, {"approach": "x"}, {"h": True}, {"L": "5"}):
            with self.assertRaises(ValueError):
                solve(bad)


class CliTest(unittest.TestCase):
    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(list(args))
        return code, out.getvalue()

    def test_sample_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "result.json"
            code, text = self.run_cli(str(INPUT), "--output", str(target))
            self.assertEqual(code, 0)
            self.assertIn("Целое решение", text)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8"))["s_int"], 121)

    def test_approach_override(self):
        code, text = self.run_cli(str(INPUT), "--approach", "guaranteed")
        self.assertEqual(code, 0)
        self.assertIn("guaranteed", text)

    def test_missing_file(self):
        code, text = self.run_cli("missing.json")
        self.assertEqual(code, 1)
        self.assertIn("Ошибка", text)
