"""Run from this directory with python3 -m unittest."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import unittest

import numpy as np

from spectra import band_mean, dedisperse, delays, fold, power_spectrum


class TestSpectra(unittest.TestCase):
    def test_reference_and_units(self):
        # DM 1 across 500 and 1000 MHz gives a 12.446424 millisecond delay.
        np.testing.assert_array_equal(delays([500, 1000], 1, 0.001), [12, 0])

    def test_alignment_in_either_channel_order(self):
        data = np.zeros((20, 2))
        data[14, 0] = data[2, 1] = 1
        data[0, 0] = 99  # Early low-frequency sample must never wrap around.
        expected = np.zeros(8)
        expected[2] = 1
        for order in (1, -1):
            result = dedisperse(data[:, ::order], [500, 1000][::order], 1, 0.001)
            np.testing.assert_array_equal(result, expected)

    def test_zero_dm(self):
        data = np.arange(12).reshape(4, 3)
        np.testing.assert_array_equal(dedisperse(data, [8, 12, 10], 0, 1), [1, 4, 7, 10])

    def test_average_before_taking_amplitude_and_phase(self):
        z = band_mean([[1j, -1j], [1 + 2j, -1 + 2j]])
        np.testing.assert_allclose(z, [0, 2j])
        self.assertAlmostEqual(np.angle(z[1]), np.pi / 2)

    def test_periodogram_uses_integration_spacing(self):
        t = np.arange(100) / 100
        f, p = power_spectrum(8 + np.sin(2 * np.pi * 10 * t), 0.01)
        self.assertEqual(f[p.argmax()], 10)
        self.assertAlmostEqual(p[0], 0)

    def test_fold_counts_gaps_and_partial_cycles(self):
        profile, counts = fold([0, 0.5, 1, 2.75], [1, 2, 5, 8], 1, 4)
        np.testing.assert_array_equal(counts, [2, 0, 1, 1])
        np.testing.assert_allclose(profile, [3, np.nan, 2, 8])

    def test_rejects_invalid_inputs(self):
        for args in (
            ([[1]], [1, 2], 0, 1),
            ([[1, 2]], [500, 1000], 1, 0.001),
            ([[1]], [0], 1, 1),
            ([[1]], [1], -1, 1),
            ([[1j]], [1], 1, 1),
            ([[np.nan]], [1], 1, 1),
            ([[1]], [1], 0, 0),
        ):
            with self.assertRaises(ValueError):
                dedisperse(*args)
        with self.assertRaises(ValueError):
            fold([1, 1], [1, 2], 1, 4)
        with self.assertRaises(ValueError):
            fold([0], [1], 0, 4)
        with self.assertRaises(ValueError):
            fold([0], [1], 1, 0)
        with self.assertRaises(ValueError):
            power_spectrum([1, 2], 0)


class TestPulseExercise(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).with_name("pulse-folding.ipynb")
        cls.run_data = {}
        cases = {"setup", "pulse", "align-data", "period", "profiles",
                 "tail", "visibility", "auto-power"}
        with redirect_stdout(StringIO()), np.errstate(divide="raise", invalid="raise"):
            for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
                if cell["cell_type"] == "code" and cell["id"] in cases:
                    exec("".join(cell["source"]), cls.run_data)

    def test_injected_period_and_coverage(self):
        self.assertAlmostEqual(self.run_data["recovered"], 0.064)
        np.testing.assert_array_equal(self.run_data["counts"], np.full(32, 128))

    def test_tail_survives_alignment_without_wrap(self):
        d = self.run_data
        narrow, pulse = d["narrow"], d["restored"]
        self.assertEqual(len(pulse), len(narrow) + len(d["response"]) - 1)
        self.assertAlmostEqual(pulse.sum(), narrow.sum())
        self.assertGreater(pulse.argmax(), narrow.argmax())
        self.assertLess(pulse.max(), narrow.max())
        self.assertGreater(pulse[-1], 0)
        for i, start in enumerate(d["lag"]):
            expected = np.pad(pulse, (start, d["lag"].max() - start))
            np.testing.assert_allclose(d["single"][:, i], expected)

    def test_cancellation_and_missing_power(self):
        d = self.run_data
        np.testing.assert_allclose(d["auto_a"], [16, 16, 0])
        np.testing.assert_allclose(d["auto_b"], [0.25, 0.25, 0.25])
        np.testing.assert_allclose(d["cross_mean"], [2j, 0, 0])
        np.testing.assert_allclose(d["rho"], [1j, 0, np.nan])
        np.testing.assert_allclose(d["angle"], [np.pi / 2, np.nan, np.nan])


if __name__ == "__main__":
    unittest.main()
