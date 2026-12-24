"""Small NumPy exercises based on the WVU RAIL 2018 observing notebooks.

See README.md for provenance, units and limits. Rows are integrations and
columns are channels. A time series always has one value per integration.
"""

import numpy as np


def _array(values, ndim, *, complex_ok=False):
    a = np.asarray(values)
    if a.ndim != ndim or not a.size or a.dtype.kind not in "iufc":
        raise ValueError(f"Expected a nonempty {ndim}-dimensional numeric array")
    if not complex_ok and np.iscomplexobj(a):
        raise ValueError("Expected real power samples")
    if not np.isfinite(a).all():
        raise ValueError("Nonfinite values need a flagging policy before analysis")
    return a.astype(np.complex128 if np.iscomplexobj(a) else np.float64, copy=False)


def band_mean(spectra):
    """Average channels per integration. For cross spectra keep complex phase."""
    return _array(spectra, 2, complex_ok=True).mean(axis=1)


def delays(frequencies_mhz, dm, sample_s):
    """Return integer lags relative to the highest frequency, DM in pc cm^-3."""
    f = _array(frequencies_mhz, 1)
    if np.any(f <= 0) or not np.isfinite(dm) or dm < 0:
        raise ValueError("Use positive frequencies and a nonnegative DM")
    if not np.isfinite(sample_s) or sample_s <= 0:
        raise ValueError("The sample interval must be positive")
    # The 2018 notebooks use 4,148,808 milliseconds with frequencies in MHz.
    lag_s = 4148.808 * dm * (f**-2 - f.max()**-2)
    return np.rint(lag_s / sample_s).astype(np.int64)


def dedisperse(power, frequencies_mhz, dm, sample_s):
    """Align uniformly sampled channels and average only the shared time span.

    The first output sample has the timestamp of the first high-frequency
    sample. Low frequencies arrive later, so read them farther into the run.
    """
    data = _array(power, 2)
    lag = delays(frequencies_mhz, dm, sample_s)
    if len(lag) != data.shape[1]:
        raise ValueError("Provide one frequency per channel")
    length = len(data) - lag.max()
    if length <= 0:
        raise ValueError("The observation is too short for this dispersion delay")
    total = np.zeros(length)
    for channel, start in enumerate(lag):
        total += data[start:start + length, channel]
    return total / len(lag)


def power_spectrum(series, sample_s):
    """Return frequency in Hz and unscaled squared FFT magnitude, DC removed."""
    samples = _array(series, 1)
    if not np.isfinite(sample_s) or sample_s <= 0:
        raise ValueError("The sample interval must be positive")
    frequency = np.fft.rfftfreq(len(samples), d=sample_s)
    return frequency, np.abs(np.fft.rfft(samples - samples.mean())) ** 2


def fold(time_s, series, period_s, bins):
    """Average samples by phase since time zero and report bin counts.

    Time gaps do not create samples. Empty bins have a NaN mean.
    """
    times = _array(time_s, 1)
    samples = _array(series, 1)
    if len(times) != len(samples) or np.any(np.diff(times) <= 0):
        raise ValueError("Supply one strictly increasing time per sample")
    if not np.isfinite(period_s) or period_s <= 0:
        raise ValueError("The folding period must be positive")
    if isinstance(bins, bool) or not isinstance(bins, (int, np.integer)) or bins < 1:
        raise ValueError("The number of bins must be a positive integer")
    phase = (times / period_s) % 1
    index = np.minimum((phase * bins).astype(int), bins - 1)
    counts = np.bincount(index, minlength=bins)
    sums = np.bincount(index, weights=samples, minlength=bins)
    means = np.full(bins, np.nan)
    np.divide(sums, counts, out=means, where=counts > 0)
    return means, counts
