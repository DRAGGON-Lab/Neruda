"""Check model values and deterministic figure receipts across the two bundles."""

import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import latex, scaffold
from templates.common.figures.source import build


class RCShowcaseTests(unittest.TestCase):
    def test_analytic_and_euler_predictions_share_a_grid(self):
        tau, grid = build.predictions(json.loads(build.DATA.read_text()))
        self.assertEqual(tau, 2)
        self.assertEqual(len(grid), 13)
        self.assertEqual(grid[0], (0, 4, 4))
        self.assertEqual(grid[-1][0], 6)
        for index, (time, exact, euler) in enumerate(grid):
            self.assertEqual(time, index * 0.5)
            self.assertAlmostEqual(float(exact), 4 * math.exp(-float(time) / 2))
            self.assertAlmostEqual(float(euler), 4 * 0.75 ** index)
        time, exact, euler = max(grid, key=lambda row: abs(row[1] - row[2]))
        self.assertEqual(time, 2)
        self.assertAlmostEqual(float(exact - euler), 0.2058927646857693)

    def test_table_uses_unrounded_paired_samples_from_the_plot_parameters(self):
        defaults = json.loads(build.DATA.read_text())
        cases = (
            (defaults, (
                "Initial & 0 & 4.000 & 4.000 & 0.000",
                "Largest gap & 2 & 1.472 & 1.266 & 0.206",
                "Final & 6 & 0.199 & 0.127 & 0.072",
            )),
            (defaults | {"initial_voltage_volt": "8", "end_seconds": "0.5"}, (
                "Initial & 0 & 8.000 & 8.000 & 0.000",
                "Largest gap & 0.5 & 6.230 & 6.000 & 0.230",
                "Final & 0.5 & 6.230 & 6.000 & 0.230",
            )),
        )
        for params, expected in cases:
            with self.subTest(params=params):
                tex = build.plot(params).decode("ascii")
                rows = tex.split(r"\newcommand{\nerudaRCsampleRows}{%" + "\n")[1].splitlines()[:3]
                self.assertEqual(rows, [row + r" \\" for row in expected])

    def test_invalid_model_inputs_are_refused(self):
        defaults = json.loads(build.DATA.read_text())
        for edit in ({"version": True}, {"step_seconds": "2"},
                     {"end_seconds": "6.1"}, {"capacitance_farad": "NaN"}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                build.plot(defaults | edit)

    def test_bundles_generate_the_same_vector_and_reject_a_stale_receipt(self):
        with tempfile.TemporaryDirectory(prefix="Neruda figure test ") as path:
            parent = Path(path).resolve()
            outputs = []
            for profile in ("article", "slides"):
                self.assertEqual(scaffold.main([profile, profile, "--parent", str(parent)]), 0)
                project = parent / profile

                def generate():
                    return subprocess.check_output(
                        [sys.executable, "figures/source/build.py"], cwd=project, text=True
                    ).strip()

                receipt_path = project / generate()
                initial = receipt_path.read_bytes()
                receipt = latex.verify_figure(project, receipt_path)
                output = (project / receipt["output"]["path"]).read_bytes()
                self.assertIn(rb"\begin{tikzpicture}", output)
                self.assertEqual(receipt["output"]["sha256"], hashlib.sha256(output).hexdigest())
                self.assertEqual(project / generate(), receipt_path)
                self.assertEqual(receipt_path.read_bytes(), initial)
                self.assertEqual((project / receipt["output"]["path"]).read_bytes(), output)
                outputs.append((initial, output))

                data = project / receipt["data"]["path"]
                data.write_bytes(data.read_bytes() + b"\n")
                with self.assertRaisesRegex(ValueError, "stale figure data"):
                    latex.verify_figure(project, receipt_path)

            self.assertEqual(*outputs)
