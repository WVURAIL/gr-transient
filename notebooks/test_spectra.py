"""Run from this directory with python3 -m unittest."""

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


if __name__ == "__main__":
    unittest.main()
