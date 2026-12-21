import glob, os
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('PangoCairo', '1.0')
from gnuradio import gr
from gnuradio.grc.gui.Platform import Platform
from gnuradio.grc.gui import Utils
from gnuradio.grc.gui.canvas import flowgraph as canvas
from gi.repository import Gtk, Gio
Gtk.init([])
app = Gtk.Application(application_id='org.example.shots', flags=Gio.ApplicationFlags.NON_UNIQUE)
app.set_default()
canvas._ContextMenu = lambda window: None
p = Platform(version=gr.version(), version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()), prefs=gr.prefs(), install_prefix=gr.prefix())
p.build_library()
os.makedirs('smoke/png', exist_ok=True)
for f in sorted(glob.glob('smoke/bench/*.grc') + glob.glob('smoke/old/*.grc')):
    fg = p.make_flow_graph(f)
    fg.grc_file_path = os.path.abspath(f)
    fg.update()
    out = 'smoke/png/%s_%s.png' % (f.split('/')[1], os.path.basename(f)[:-4])
    Utils.make_screenshot(fg, out, False)
    print('S|', out, os.path.getsize(out))
