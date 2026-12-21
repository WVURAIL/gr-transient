# Load one generated flowgraph with the radio hardware replaced by a fake source, run it for two seconds, report.
import importlib
import importlib.util
import inspect
import os
import sys
import tempfile
import time
import traceback
import types

f = os.path.abspath(sys.argv[1])
os.environ["QT_QPA_PLATFORM"] = "offscreen"
h = tempfile.mkdtemp()
os.environ["HOME"] = h
os.environ["XDG_RUNTIME_DIR"] = h
os.makedirs(h + "/.gnuradio", exist_ok=True)
os.chdir(h)
sys.argv = [f]

from gnuradio import blocks, gr  # noqa: E402

src = open(f).read()


def fake(name, n_in, n_out, size):
    """Return a constructor for a stand-in block that accepts any arguments and any set_ or get_ call."""
    def make(*a, **k):
        class Block(gr.hier_block2):
            def __init__(self):
                gr.hier_block2.__init__(self, name, gr.io_signature(n_in, max(n_in, 1) if n_in else 0, size),
                                        gr.io_signature(n_out, n_out, size))
                if n_out:
                    self.a = blocks.null_source(size)
                    self.b = blocks.throttle(size, 1e6)
                    self.connect(self.a, self.b, self)
                else:
                    self.a = blocks.null_sink(size)
                    self.connect(self, self.a)
        b = Block()
        for w in set(w for w in dir_names(src) if w.startswith(("set_", "get_"))):
            if not hasattr(b, w):
                setattr(b, w, lambda *a, **k: 0)
        return b
    return make


def dir_names(s):
    import re
    return re.findall(r"\.(\w+)\(", s)


source = fake("fake source", 0, 1, gr.sizeof_gr_complex)


def stub(name, **kw):
    m = types.ModuleType(name)
    m.__dict__.update(kw)

    def get(n):
        if "source" in n:
            return source
        raise AttributeError(n)
    m.__getattr__ = get
    sys.modules[name] = m
    if name.startswith("gnuradio."):
        setattr(sys.modules["gnuradio"], name.split(".")[1], m)


for n in ("osmosdr", "sdrplay", "sdrplay3", "limesdr", "airspy"):
    stub(n)
stub("gnuradio.audio", sink=fake("fake sink", 1, 0, gr.sizeof_float))
stub("gnuradio.soapy")
from gnuradio import iio  # noqa: E402
for n in ("pluto_source", "fmcomms2_source_fc32", "fmcomms2_source"):
    setattr(iio, n, source)
for n in ("pluto_sink", "fmcomms2_sink_fc32"):
    if hasattr(iio, n):
        setattr(iio, n, fake("fake sink", 1, 0, gr.sizeof_gr_complex))

try:
    qt = "Qt.QWidget" in src
    if qt:
        from PyQt5 import Qt
        app = Qt.QApplication(sys.argv)
    sp = importlib.util.spec_from_file_location("flow", f)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    C = [c for c in vars(m).values() if inspect.isclass(c) and issubclass(c, gr.top_block)
         and c is not gr.top_block and c.__module__ == "flow"]
    tb = C[0]()
    tb.start()
    t = time.time()
    while time.time() - t < 2.0:
        if qt:
            app.processEvents()
        time.sleep(0.02)
    tb.stop()
    tb.wait()
    res = "RUNS"
except BaseException as e:
    tr = [x for x in traceback.extract_tb(e.__traceback__) if x.filename == f]
    msg = (str(e).strip().splitlines() or [""])[0][:170]
    res = "FAILS %s: %s @ line %s: %s" % (type(e).__name__, msg, tr[-1].lineno if tr else "?", (tr[-1].line or "")[:130] if tr else "")
print("\nRESULT|" + res, flush=True)
os._exit(0)
