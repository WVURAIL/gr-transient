"""Remove dispersion for several dispersion measures (DMs).

Ported from the 2019 dedisperse_roll and dedispersed blocks by Andrew Dyck (GPL v3 or later).
"""
import numpy as np
from gnuradio import gr

# GNU Radio reads the port sizes from this code. To change them, edit these two lines.
NT = 750          # time samples in one frame
CHANNELS = 400    # frequency channels


class blk(gr.interp_block):
    """Dedisperse
    Input: one frame, NT spectra of CHANNELS channels, lowest frequency first.
    Output: one summed time series for each DM, in the order given.
    dms: dispersion measures in pc/cm^3
    f_obs, bw: center frequency and bandwidth in MHz
    time_length: length of a frame in seconds
    """

    def __init__(self, dms=[600, 601, 602, 603, 604], f_obs=1400.0, bw=10.0, time_length=0.15):
        gr.interp_block.__init__(self, name='Dedisperse',
                                 in_sig=[(np.float32, CHANNELS * NT)],
                                 out_sig=[(np.float32, NT)], interp=len(dms))
        low = f_obs - bw / 2
        freq = low + bw * np.arange(CHANNELS) / CHANNELS
        samples = 4.148808e3 / (time_length / NT) * (1 / low**2 - 1 / freq**2)
        self.shifts = np.rint(np.outer(dms, samples)).astype(int)

    def work(self, input_items, output_items):
        out = output_items[0]
        n_dms = len(self.shifts)
        time = np.arange(NT)[:, None]
        channel = np.arange(CHANNELS)
        for i in range(len(out) // n_dms):
            frame = input_items[0][i].reshape(NT, CHANNELS)
            for j, shift in enumerate(self.shifts):
                out[i * n_dms + j] = frame[(time - shift) % NT, channel].sum(axis=1, dtype=float)
        return len(out) // n_dms * n_dms
