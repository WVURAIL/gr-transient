"""Spread the blocks so none overlap, save the graph, and draw it."""
import glob, os
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('PangoCairo', '1.0')
from gi.repository import Gtk, Gio
from gnuradio import gr
from gnuradio.grc.gui.Platform import Platform
from gnuradio.grc.gui import Actions, Utils
from gnuradio.grc.gui.canvas import flowgraph as canvas
Gtk.init([])
app = Gtk.Application(application_id='org.example.shots', flags=Gio.ApplicationFlags.NON_UNIQUE)
app.set_default()
canvas._ContextMenu = lambda window: None
for a in ('TOGGLE_HIDE_DISABLED_BLOCKS', 'TOGGLE_HIDE_VARIABLES', 'TOGGLE_SHOW_BLOCK_IDS', 'TOGGLE_SHOW_FLOWGRAPH_COMPLEXITY', 'TOGGLE_SHOW_PARAMETER_EXPRESSION'):
    getattr(Actions, a).get_active = lambda: False
p = Platform(version=gr.version(), version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()), prefs=gr.prefs(), install_prefix=gr.prefix())
p.build_library()
os.makedirs('smoke/png', exist_ok=True)

def size(b):
    w, h = (b.width, b.height) if b.is_horizontal() else (b.height, b.width)
    c = b.comment if b.enabled else ''
    if c:
        w = max(w, 7 * max(len(x) for x in c.split('\n'))); h += 18 * len(c.split('\n'))
    return w, h

def hits(boxes, gx, gy):
    n = 0
    for i, (x, y, w, h) in enumerate(boxes):
        for X, Y, W, H in boxes[:i]:
            n += x < X + W + gx and X < x + w + gx and y < Y + H + gy and Y < y + h + gy
    return n

for f in sorted(glob.glob('smoke/bench/*.grc') + glob.glob('smoke/gr_testbenches/*.grc')):
    fg = p.make_flow_graph(f); fg.grc_file_path = os.path.abspath(f); fg.update()
    top = [b for b in fg.blocks if b.is_variable or b.is_import]
    top.sort(key=lambda b: (b.is_import, round(b.states['coordinate'][1] / 60), b.states['coordinate'][0]))
    body = [b for b in fg.blocks if b not in top and b is not fg.options_block]
    at = {b: tuple(b.states['coordinate']) for b in body}; sz = {b: size(b) for b in fg.blocks}
    best = None
    for sx in [1 + .05 * i for i in range(41)]:
        for sy in [1 + .05 * i for i in range(61)]:
            if best and sx * sy >= best[0]:
                break
            if not hits([(at[b][0] * sx, at[b][1] * sy, *sz[b]) for b in body], 36, 12):
                best = (sx * sy, sx, sy); break
    assert best, f
    _, sx, sy = best
    x0, y0 = min(at[b][0] for b in body) * sx, min(at[b][1] for b in body) * sy
    wide = max(at[b][0] * sx - x0 + sz[b][0] for b in body)
    x = y = 8; row = 0
    for b in [fg.options_block] + top:
        if x > 8 and x + sz[b][0] > wide:
            x, y, row = 8, y + row + 16, 0
        b.states['coordinate'] = (x, y); x += int(sz[b][0] + 23) // 8 * 8; row = max(row, int(sz[b][1] + 7) // 8 * 8)
    down = y + row + 40
    for b in body:
        b.states['coordinate'] = (8 * round((at[b][0] * sx - x0 + 40) / 8), 8 * round((at[b][1] * sy - y0 + down) / 8))
    fg.update()
    assert fg.is_valid(), f
    p.save_flow_graph(f, fg)
    out = 'smoke/png/%s_%s.png' % (f.split('/')[1], os.path.basename(f)[:-4])
    Utils.make_screenshot(fg, out, False)
    left = hits([(*b.states['coordinate'], *size(b)) for b in fg.blocks], 0, 0)
    print('S|%s|stretched %.2f by %.2f|overlaps left %d|picture %d bytes' % (out, sx, sy, left, os.path.getsize(out)))
