"""Find a pulsar of known period by adding up the harmonics in its spectrum.

Ported from the 2019 Period_Pulse_detection block by Andrew Dyck (GPL v3 or later).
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


class blk(gr.decim_block):
    """Periodic pulse detection
    Inputs: the dedispersed signal and noise, one time series for each DM.
    Output: the spectrum for the DM with the highest signal-to-noise ratio, or zeros.
    A detection needs a ratio above 10.
    n_dms: number of DMs
    rate: pulses in one second
    harmonics: sections of the spectrum to add, each one pulse rate wide
    first: section to start from
    time_length: length of a frame in seconds
    """

    def __init__(self, n_dms=200, rate=200.0, harmonics=3, first=0, time_length=0.15):
        gr.decim_block.__init__(self, name='Periodic pulse detection',
                                in_sig=[(np.float32, NT)] * 2,
                                out_sig=[(np.float32, NT)], decim=n_dms)
        self.n_dms = n_dms
        self.edges = np.rint(rate * time_length * (first + np.arange(harmonics + 1))).astype(int)
        if self.edges[-1] >= NT:
            raise ValueError('The harmonics go past the end of the spectrum.')

    def fold(self, spec):
        """Average the sections, lined up at their upper ends."""
        size = self.edges[1] - self.edges[0]
        total = np.zeros((len(spec), size))
        for a, b in zip(self.edges[:-1], self.edges[1:]):
            n = min(size, b - a)
            total[:, size - n:] += spec[:, 1 + b - n:1 + b]
        return total / (len(self.edges) - 1)

    def work(self, input_items, output_items):
        out = output_items[0]
        for i in range(len(out)):
            rows = slice(i * self.n_dms, (i + 1) * self.n_dms)
            spec = spectrum(input_items[0][rows])
            signal, noise = self.fold(spec), self.fold(spectrum(input_items[1][rows]))
            ratio = (signal.max(axis=1) - noise.mean(axis=1)) / noise.std(axis=1)
            found = ratio.max() > 10
            out[i] = spec[ratio.argmax()] if found else 0
            print('PULSAR DETECTED' if found else 'NO PULSAR DETECTED', flush=True)
        return len(out)
