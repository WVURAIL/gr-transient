"""Open each graph before and after the rename; compare its errors, its window and its program."""
import glob
import hashlib
import os
import shutil
import numpy as np
from gnuradio import gr
from gnuradio.grc.core.platform import Platform

platform = Platform(name='check', prefs=gr.prefs(), version=gr.version(),
                    version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
platform.build_library()


def look(kind, n):
    fg = platform.make_flow_graph('smoke/%s/%s.grc' % (kind, n))
    fg.rewrite()
    fg.validate()
    errors = sorted('%s: %s' % (getattr(e, 'name', e), ' '.join(str(m).split())) for e, m in fg.iter_error_messages())
    fg._renew_namespace()
    window = np.asarray(fg.namespace['custom_window'])
    made = 'not made'
    try:
        out = '/tmp/g/%s/%s' % (kind, n)
        os.makedirs(out)
        g = platform.Generator(fg, out)
        g.write()
        if fg.is_valid():
            shutil.copy(g.file_path, 'smoke/out_%s/%s.py' % (kind, n))
        made = open(g.file_path).read().replace('sinc_window', 'sinc')
    except Exception as e:
        made = 'not made: %s' % type(e).__name__
    return fg.is_valid(), [e.replace('sinc_window', 'sinc') for e in errors], window, made, len(fg.connections), len(fg.blocks)


for f in sorted(glob.glob('smoke/old/*.grc')):
    n = os.path.basename(f)[:-4]
    a, b = look('old', n), look('new', n)
    x, y = a[3].splitlines(), b[3].splitlines()
    print('G|%s|valid %s %s|errors %d %d same %s|window %s same %s|connections %d %d|blocks %d %d|program lines %d %d only before: %s only after: %s' % (
        n, a[0], b[0], len(a[1]), len(b[1]), a[1] == b[1], a[2].shape, np.array_equal(a[2], b[2]), a[4], b[4], a[5], b[5], len(x), len(y),
        [l.strip() for l in set(x) - set(y)][:4], [l.strip() for l in set(y) - set(x)][:4]))
    if a[1] != b[1]:
        print('G|%s|differs: %s' % (n, sorted(set(a[1]) ^ set(b[1]))[:4]))
