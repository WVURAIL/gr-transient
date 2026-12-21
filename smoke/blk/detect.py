"""Find pulses by comparing a dedispersed signal with noise.

Ported from the 2019 Pulse_Detection block by Andrew Dyck (GPL v3 or later).
"""
import numpy as np
from gnuradio import gr

# GNU Radio reads the port sizes from this code. To change them, edit this line.
NT = 750    # time samples in one frame


def snr(signal, noise, width, sigma):
    """Signal-to-noise ratio of the pulses in one time series, after a Gaussian matched filter."""
    pulse = np.exp(-0.5 * (np.arange(-(width // 2), width // 2) / sigma)**2)
    s = np.convolve(signal, pulse, mode='same')
    n = np.convolve(noise, pulse, mode='valid')
    # a peak is above the mean and above the two samples on each side
    peak = s > s.mean()
    for k in (-2, -1, 1, 2):
        peak &= s > np.roll(s, k)
    peak[-1] = False
    return (s[peak].mean() - n.mean()) / n.std() if peak.any() else 0.0


class blk(gr.decim_block):
    """Pulse detection
    Inputs: the signal and the noise, one time series for each DM.
    Output: the series with the highest signal-to-noise ratio, or zeros.
    A detection needs a ratio above 10 for at least two DMs.
    n_dms: number of DMs
    width: samples in one pulse period
    sigma: pulse width in samples (standard deviation)
    """

    def __init__(self, n_dms=5, width=25, sigma=2.0):
        gr.decim_block.__init__(self, name='Pulse detection',
                                in_sig=[(np.float32, NT)] * 2,
                                out_sig=[(np.float32, NT)], decim=n_dms)
        self.n_dms = n_dms
        self.width = width
        self.sigma = sigma

    def work(self, input_items, output_items):
        out = output_items[0]
        for i in range(len(out)):
            rows = slice(i * self.n_dms, (i + 1) * self.n_dms)
            signal, noise = input_items[0][rows], input_items[1][rows]
            ratio = np.array([snr(s, n, self.width, self.sigma) for s, n in zip(signal, noise)])
            found = (ratio > 10).sum() > 1
            out[i] = signal[ratio.argmax()] if found else 0
            print('PULSAR DETECTED' if found else 'NO PULSAR DETECTED', flush=True)
        return len(out)
