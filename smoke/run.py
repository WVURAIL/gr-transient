"""Run one generated bench program on the 2019 data and compare each new block with the 2019 code."""
import contextlib, importlib.util, io, os, sys, time, types, warnings
import numpy as np
import scipy.signal as sg
warnings.filterwarnings('ignore')
sg.tukey = sg.windows.tukey
path = os.path.abspath(sys.argv[1]); refs = os.path.abspath('smoke/ref'); data = os.path.abspath('examples/transients/data/pulse-simulation-2019')
os.environ['QT_QPA_PLATFORM'] = 'offscreen'
os.environ['DSPIRA_OUTPUT_DIR'] = '/tmp'
os.chdir(os.path.dirname(path)); sys.path.insert(0, os.getcwd())
name = os.path.basename(path)[:-3]
from gnuradio import blocks, gr
from PyQt5 import Qt
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
R = {n: load('ref_' + n, '%s/%s.py' % (refs, n)) for n in ('dedisperse_roll', 'Pulse_Detection', 'period', 'spectral')}
app = Qt.QApplication(sys.argv)
flow = load(name, path)
said = io.StringIO()
tb = getattr(flow, name)()
taps = {}
for n, b in list(vars(tb).items()):
    if n.startswith(('dedisperse_', 'detect_')):
        taps[n] = blocks.vector_sink_f(750); tb.connect((b, 0), (taps[n], 0))
    if n == 'pulse_ratio':
        taps[n] = blocks.vector_sink_f(1); tb.connect((b, 0), (taps[n], 0))
heads = {}
if not taps:
    for n, b in vars(tb).items():
        if n.startswith('blocks_nlog10') or n == 'blocks_complex_to_real_0_0' or n == 'blocks_complex_to_real_0':
            heads[n] = blocks.vector_sink_f(b.output_signature().sizeof_stream_item(0) // 4); tb.connect((b, 0), (heads[n], 0))
seconds = float(os.environ.get('SECONDS_', 12))
tb.start(); tb.show()
t = time.time()
while time.time() - t < seconds:
    app.processEvents(); time.sleep(0.02)
tb.stop(); tb.wait()
got = {n: np.array(s.data(), dtype=np.float32) for n, s in taps.items()}
V, NT = 400, 750
def frames(f, n=3):
    x = np.fromfile('%s/%s' % (data, f), np.int16).astype(float); x = np.tile(x[::2] + 1j * x[1::2], n)
    w = tb.custom_window
    d = lambda k: np.concatenate([np.zeros(k * V), x[:len(x) - k * V]]).reshape(-1, V)
    p = np.abs(np.fft.fftshift(np.fft.fft(d(0) * w[-V:] + d(1) * w[2 * V:3 * V] + d(2) * w[V:2 * V] + d(3) * w[:V], axis=1), axes=1))**2
    return p.reshape(-1, 5, V).sum(1).reshape(-1, NT * V).astype(np.float32)
rel = lambda a, b: float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-30))
print('T|%s|ran %g s; %s' % (name, seconds, {n: len(x) for n, x in got.items()} or {n: len(h.data()) for n, h in heads.items()}))
if taps:
    dms = list(tb.dms); f = 1420.0 if 'pulsar' in name else 1400.0; k = len(dms); ref = {}
    for n in ('signal', 'noise'):
        if 'dedisperse_' + n in got:
            x = frames(n + '-int16.bin')
            ref[n] = [R['dedisperse_roll']._dedisperse(y.copy(), V, dms, f, 10.0, NT, .15, k).reshape(k, NT) for y in x]
            g = got['dedisperse_' + n]; g = g[:len(g) // (k * NT) * k * NT].reshape(-1, k, NT)
            print('T|%s|dedisperse_%s: %d frames, largest difference from the 2019 code %s' % (name, n, len(g), ['%.1e' % rel(g[i], ref[n][min(i, 2)]) for i in range(min(len(g), 4))]))
    if 'noise' in ref and 'record' in os.environ.get('SAVE', ''):
        pass
    if 'detect_pulse' in got or 'detect_periodic' in got:
        n = 'detect_pulse' if 'detect_pulse' in got else 'detect_periodic'
        g = got[n].reshape(-1, NT); res = []
        for i in range(min(len(g), 3)):
            s, z = ref['signal'][i].astype(np.float32), ref['noise'][i].astype(np.float32)
            with contextlib.redirect_stdout(io.StringIO()):
                if n == 'detect_pulse':
                    ob = R['Pulse_Detection'].Pulse_Detection(25, 2.0, NT, dms); snr = R['Pulse_Detection']._detection(s.astype(float), z.astype(float), 25, 2.0, NT, k)[0]
                else:
                    ob = R['period'].Period_Pulse_detection(NT, dms, 1 / .005, 3, 0, .15 / 750.0); snr = R['period'].detection(s.astype(float), z.astype(float), NT, k, 1 / .005, 3, 0, .15 / 750.0)[0]
                o = np.zeros((1, NT), np.float32); ob.work([s, z], [o])
            res.append('%.1e (best ratio %.2f at DM %s, %s)' % (rel(g[i], o[0]), np.nanmax(snr), dms[int(np.nanargmax(snr))], 'pulse shown' if g[i].any() else 'zeros'))
        print('T|%s|%s: %d frames, difference from the 2019 code %s' % (name, n, len(g), res))
    if 'pulse_ratio' in got:
        z = np.fromfile(data + '/noise-dedispersed-dm20.bin', np.float32) if os.path.exists(data + '/noise-dedispersed-dm20.bin') else None
        o = [R['Pulse_Detection']._detection(s.copy(), z.astype(float).reshape(1, NT), 25, 2.0, NT, 1)[0][0] for s in ref['signal']]
        print('T|%s|pulse_ratio: got %s, 2019 code %s' % (name, got['pulse_ratio'][:3], np.round(o, 4)))
if 'noise' in name:
    import h5py
    p = tb.recfile; tb.radio_astro_hdf5_sink_0.h5.flush()
    h = h5py.File(p, 'r') if False else tb.radio_astro_hdf5_sink_0.h5
    d = np.array(h['spectrum']); r = np.array(ref['noise'][1][0], np.float32)
    print('T|%s|recorder: %s rows %s, difference from the 2019 code %s' % (name, p, d.shape, ['%.1e' % rel(d[i], ref['noise'][min(i, 2)][0]) for i in range(min(3, len(d)))]))
    np.asarray(d[1], '<f4').tofile('/tmp/noise-dedispersed-dm20.bin')
sys.stdout.flush(); os._exit(0)
