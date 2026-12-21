"""Find a pulsar from the peaks in its spectrum.

Ported from the 2019 Pulse_detection block by Andrew Dyck (GPL v3 or later).
"""
import numpy as np
from gnuradio import gr

# GNU Radio reads the port sizes from this code. To change them, edit this line.
NT = 750    # time samples in one frame


def spectrum(x):
    """Size of the Fourier transform along each row, with the ends tapered to zero."""
    n = np.arange(int(0.003 * (NT - 1)) + 1)
    taper = 0.5 * (1 - np.cos(2 * np.pi * n / (0.006 * (NT - 1))))
    window = np.ones(NT)
    window[:len(n)] = taper
    window[-len(n):] = taper[::-1]
    return np.abs(window * np.fft.fft(x, axis=1))


def peaks(x, level):
    """Samples above the level and above the two samples on each side."""
    found = x > level
    for k in (-2, -1, 1, 2):
        found &= x > np.roll(x, k)
    found[-1] = False
    return x[found]


class blk(gr.decim_block):
    """Spectral pulse detection
    Inputs: the dedispersed signal and noise, one time series for each DM.
    Output: the time series with the highest signal-to-noise ratio, or zeros.
    A detection needs a ratio above 10.
    n_dms: number of DMs
    width: samples in the matched filter
    sigma: width of its Gaussian in samples (standard deviation)
    """

    def __init__(self, n_dms=200, width=25, sigma=0.9):
        gr.decim_block.__init__(self, name='Spectral pulse detection',
                                in_sig=[(np.float32, NT)] * 2,
                                out_sig=[(np.float32, NT)], decim=n_dms)
        self.n_dms = n_dms
        self.pulse = np.exp(-0.5 * (np.arange(-(width // 2), width // 2) / sigma)**2)

    def ratios(self, signal, noise):
        s = np.array([np.convolve(x, self.pulse, mode='same') for x in spectrum(signal)])
        n = np.array([np.convolve(x, self.pulse, mode='valid') for x in spectrum(noise)])
        level = 10 * s.mean(axis=1)
        wanted = len(peaks(s[0], level[0]))
        for i in range(len(s)):
            # lower the level until this DM has as many peaks as the first one
            for c in range(3, 10):
                if len(peaks(s[i], level[i])) >= wanted:
                    break
                level[i:] = 20 / c * s[i:].mean(axis=1)
        found = [peaks(x, y) for x, y in zip(s, level)]
        height = np.array([x.mean() if len(x) else 0 for x in found])
        return (height - n.mean(axis=1)) / n.std(axis=1)

    def work(self, input_items, output_items):
        out = output_items[0]
        for i in range(len(out)):
            rows = slice(i * self.n_dms, (i + 1) * self.n_dms)
            signal = input_items[0][rows]
            ratio = self.ratios(signal, input_items[1][rows])
            found = ratio.max() > 10
            out[i] = signal[ratio.argmax()] if found else 0
            print('PULSAR DETECTED' if found else 'NO PULSAR DETECTED', flush=True)
        return len(out)
