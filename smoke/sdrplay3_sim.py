"""Stand-in for gr-sdrplay3's rsp1a: only its real methods, with its real argument types and gain tables."""
import numpy as np
from gnuradio import blocks, gr
from collections import namedtuple

RATE = (62.5e3, 10.66e6)


def stream_args(output_type="fc32", channels_size=1):
    assert output_type == "fc32" and channels_size == 1
    return namedtuple("stream_args", "output_type channels_size")(output_type, channels_size)


class rsp1a(gr.hier_block2):
    def __init__(self, selector, stream_args):
        assert isinstance(selector, str)
        gr.hier_block2.__init__(self, "rsp1a", gr.io_signature(0, 0, 0), gr.io_signature(1, 1, gr.sizeof_gr_complex))
        self.n = blocks.vector_source_c((0.01 * np.random.normal(size=8192)).astype(complex).tolist(), True)
        self.t = blocks.throttle(gr.sizeof_gr_complex, 1e6)
        self.connect(self.n, self.t, self)
        self.s = dict(rate=2e6, freq=0.0, bw=0, lna=0, ifgr=50)
        self.errors = []

    def _num(self, v):
        if isinstance(v, (str, bytes)) or v is None:
            raise TypeError("incompatible function arguments")
        return float(v)

    def _bool(self, name, v):
        if not isinstance(v, (bool, np.bool_)):
            raise TypeError("%s(): incompatible function arguments: %r" % (name, v))
        self.s[name] = bool(v)

    def _table(self):
        f = self.s["freq"]
        for top, t in ((60e6, (0, 6, 12, 18, 37, 42, 61)), (420e6, (0, 6, 12, 18, 20, 26, 32, 38, 57, 62)),
                       (1000e6, (0, 7, 13, 19, 20, 27, 33, 39, 45, 64)), (2000e6, (0, 6, 12, 20, 26, 32, 38, 43, 62))):
            if f <= top:
                return t
        return ()

    def set_sample_rate(self, rate, synchronous=False):
        rate = self._num(rate)
        if not RATE[0] <= rate <= RATE[1]:
            self.errors.append("invalid sample rate %g" % rate)
            return self.s["rate"]
        self.s["rate"] = rate
        self.s["bw"] = max([b for b in (200e3, 300e3, 600e3, 1536e3, 5e6, 6e6, 7e6, 8e6) if b <= rate] or [200e3])
        return rate

    def set_center_freq(self, freq, synchronous=False):
        self.s["freq"] = self._num(freq)
        return self.s["freq"]

    def set_bandwidth(self, bandwidth):
        b = self._num(bandwidth)
        if b > self.s["rate"]:
            self.errors.append("bandwidth above sample rate")
        if b:
            self.s["bw"] = b

    def set_gain(self, gain, name, synchronous=False):
        gain = self._num(gain)
        if name == "IF":
            if not 20 <= -gain <= 59:
                self.errors.append("IF gain reduction %g" % -gain)
            self.s["ifgr"] = int(-gain)
        elif name == "RF":
            t = self._table()
            self.s["lna"] = min(range(len(t)), key=lambda i: abs(int(-gain) - t[i]))
        elif name == "LNAstate":
            if 0 <= int(gain) < len(self._table()):
                self.s["lna"] = int(gain)
            else:
                self.errors.append("invalid LNA state: %d" % int(gain))
        else:
            self.errors.append("invalid gain name: %s" % name)

    def set_gain_mode(self, automatic):
        self._bool("agc", automatic)

    def set_freq_corr(self, ppm):
        self.s["ppm"] = self._num(ppm)

    def set_agc_setpoint(self, set_point):
        assert isinstance(set_point, int)

    def set_dc_offset_mode(self, enable):
        self._bool("dc", enable)

    def set_iq_balance_mode(self, enable):
        self._bool("iq", enable)

    def set_rf_notch_filter(self, enable):
        self._bool("rfnotch", enable)

    def set_dab_notch_filter(self, enable):
        self._bool("dabnotch", enable)

    def set_biasT(self, enable):
        self._bool("biasT", enable)

    def set_debug_mode(self, enable):
        self._bool("debug", enable)

    def set_sample_sequence_gaps_check(self, enable):
        self._bool("gaps", enable)

    def set_show_gain_changes(self, enable):
        self._bool("showgain", enable)

    def set_stream_tags(self, enable):
        self._bool("tags", enable)
