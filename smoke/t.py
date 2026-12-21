import contextlib, importlib.util, io, os, sys, time, warnings
import numpy as np, scipy.signal as sg
warnings.filterwarnings('ignore'); sg.tukey = sg.windows.tukey
root = os.getcwd(); data = root + '/examples/transients/data/pulse-simulation-2019'
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
L = load('legacy_bench', root + '/examples/transients/bench/legacy_bench.py')
R = {n: load(n, '%s/smoke/ref/%s.py' % (root, n)) for n in ('dedisperse_roll', 'Pulse_Detection')}
from gnuradio import blocks
from PyQt5 import Qt
app = Qt.QApplication(sys.argv); tb = L.top_block(); taps = {}
for n, size in (('dedisperse_signal', 750), ('dedisperse_noise', 750), ('pulse_ratio_0', 1)):
    taps[n] = blocks.vector_sink_f(size); tb.connect((getattr(tb, n), 0), (taps[n], 0))
tb.resize(1000, 1400); tb.start(); tb.show(); t = time.time(); told = False
while time.time() - t < 12:
    app.processEvents(); time.sleep(.02)
    if not told and time.time() - t > 6:
        tb.set_delay1(10); tb.set_samp_rate(5e6); tb.set_samp_rate(10e6); told = True
tb.grab().save('smoke/window.png'); tb.stop(); tb.wait()
V, NT = 400, 750
def frames(f, n=3):
    x = np.fromfile('%s/%s' % (data, f), np.int16).astype(float); x = np.tile(x[::2] + 1j * x[1::2], n); w = tb.custom_window
    d = lambda k: np.concatenate([np.zeros(k * V), x[:len(x) - k * V]]).reshape(-1, V)
    p = np.abs(np.fft.fftshift(np.fft.fft(d(0) * w[-V:] + d(1) * w[2 * V:3 * V] + d(2) * w[V:2 * V] + d(3) * w[:V], axis=1), axes=1))**2
    return p.reshape(-1, 5, V).sum(1).reshape(-1, NT * V).astype(np.float32)
ref = {n: np.array([R['dedisperse_roll']._dedisperse(y.copy(), V, [20], 1400.0, 10.0, NT, .15, 1).reshape(NT) for y in frames(n + '-int16.bin')]) for n in ('signal', 'noise')}
bad = 0
for n in ref:
    g = np.array(taps['dedisperse_' + n].data()).reshape(-1, NT); r = np.array([ref[n][min(i, 2)] for i in range(len(g))]); e = np.abs(g - r).max() / np.abs(r).max(); bad += e > 1e-6
    print('T| %s: %d frames, largest difference from the 2019 Python code %.1e' % (n, len(g), e))
q = []
for i in range(3):
    with contextlib.redirect_stdout(io.StringIO()):
        q.append(R['Pulse_Detection']._detection(ref['signal'][i][None].astype(float), ref['noise'][i][None].astype(float), 25, 2.0, NT, 1)[0][0])
g = np.array(taps['pulse_ratio_0'].data()); r = np.array([q[min(i, 2)] for i in range(len(g))]); bad += np.abs(g - r).max() > 1e-4
print('T| ratio: %d values, %s; 2019 code %s; largest difference %.1e' % (len(g), np.round(g[:3], 4), np.round(q, 4), np.abs(g - r).max())); print('T| result', 'FAIL' if bad else 'pass'); sys.stdout.flush(); os._exit(bad > 0)
