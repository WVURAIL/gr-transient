"""Signal-to-noise ratio of the pulses in a dedispersed signal.

Ported from the first Pulse_Detection block by Andrew Dyck, July 9, 2019 (GPL v3 or later).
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


class blk(gr.sync_block):
    """Pulse signal-to-noise
    Inputs: the signal and the noise, one time series for each DM.
    Output: one ratio for each series.
    width: samples in one pulse period
    sigma: pulse width in samples (standard deviation)
    """

    def __init__(self, width=25, sigma=2.0):
        gr.sync_block.__init__(self, name='Pulse signal-to-noise',
                               in_sig=[(np.float32, NT)] * 2, out_sig=[np.float32])
        self.width = width
        self.sigma = sigma

    def work(self, input_items, output_items):
        out = output_items[0]
        for i in range(len(out)):
            out[i] = snr(input_items[0][i], input_items[1][i], self.width, self.sigma)
        return len(out)
