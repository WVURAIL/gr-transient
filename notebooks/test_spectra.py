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


def run_exercise(period=None):
    """Run the calculation cells of the notebook, with another period if given."""
    path = Path(__file__).with_name("pulse-folding.ipynb")
    data = {}
    cases = {"setup", "pulse", "align-data", "period", "profiles",
             "tail", "visibility", "auto-power"}
    with redirect_stdout(StringIO()), np.errstate(divide="raise", invalid="raise"):
        for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
            if cell["cell_type"] == "code" and cell["id"] in cases:
                source = "".join(cell["source"])
                if period is not None:
                    source = source.replace("period = 0.064", f"period = {period}")
                exec(source, data)
    if period is not None and data["period"] != period:
        raise ValueError("The setup cell no longer sets period = 0.064")
    return data


class TestPulseExercise(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_data = run_exercise()

    def test_injected_period_and_coverage(self):
        self.assertAlmostEqual(self.run_data["recovered"], 0.064)
        np.testing.assert_array_equal(self.run_data["counts"], np.full(32, 128))

    def test_period_between_fourier_bins(self):
        # 4.096 s holds 81.92 periods of 50 ms, so the strongest bin is 82.
        d = run_exercise(0.050)
        self.assertEqual(d["harmonic"], 1)
        self.assertAlmostEqual(d["recovered"], 4.096 / 82)
        self.assertAlmostEqual(d["drift"], 0.08)
        self.assertTrue(0.25 < d["peak_phase"] < 0.25 + 0.08)

    def test_strongest_bin_can_be_a_harmonic(self):
        # 4.096 s holds 64.504 periods of 63.5 ms and 21.333 periods of 192 ms.
        # The second harmonic is near bin 129 and the third is on bin 64.
        for period, harmonic, recovered in ((0.0635, 2, 8.192 / 129), (0.192, 3, 0.192)):
            with self.subTest(period=period):
                d = run_exercise(period)
                self.assertEqual(d["harmonic"], harmonic)
                self.assertAlmostEqual(d["recovered"], recovered)

    def test_whole_millisecond_periods(self):
        # Every cell must run. For these periods the strongest bin is the
        # one nearest a harmonic, so it misses by at most half a bin.
        for ms in range(20, 201):
            with self.subTest(period_ms=ms):
                d = run_exercise(ms / 1000)
                miss = abs(d["peak_hz"] - d["harmonic"] * 1000 / ms)
                self.assertLessEqual(miss, d["hz"][1] / 2)

    def test_empty_phase_bins(self):
        # With a period of 16 samples some of the 32 phase bins get no sample.
        d = run_exercise(0.016)
        self.assertEqual(d["counts"].min(), 0)
        self.assertLess(abs(d["peak_phase"] - 0.25), 0.05)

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
