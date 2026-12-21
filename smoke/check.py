"""Open every GNU Radio 3.7 graph in GNU Radio 3.10 and say what happens."""
import os
import py_compile
import sys
from gnuradio import gr
from gnuradio.grc.core import Messages
from gnuradio.grc.core.platform import Platform
from gnuradio.grc.converter import flow_graph as conv

platform = Platform(name='check', prefs=gr.prefs(), version=gr.version(),
                    version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
platform.build_library()
log = []
Messages.register_messenger(lambda m: log.append(m.strip()))
seen = {}
for line in open('smoke/list.tsv'):
    sha, repo, path = line.rstrip('\n').split('\t')
    if sha in seen:
        continue
    seen[sha] = 1
    f = os.path.join('/tmp/src', repo.split('/')[1].split('@')[0], path)
    out = '/tmp/gen/' + sha[:8]
    os.makedirs(out, exist_ok=True)
    del log[:]
    try:
        data = conv.from_xml(f)
        fg = platform.make_flow_graph(f)
        fg.rewrite()
        fg.validate()
        names = {b.name: b for b in fg.blocks}
        missing = sorted({b['id'] for b in data['blocks'] if names[b['name']].is_dummy_block})
        dropped = sorted({'%s.%s=%s' % (b['id'], k, str(v)[:30]) for b in data['blocks'] for k, v in b['parameters'].items()
                          if v and not names[b['name']].is_dummy_block and k not in names[b['name']].params and k != 'bus_conns'})
        errors = sorted({'%s: %s' % (str(e[0])[:70], str(e[1]).replace('\n', ' ')[:130]) for e in fg.iter_error_messages()})
        lost = len(data['connections']) - len(fg.connections)
        if fg.is_valid():
            g = platform.Generator(fg, out)
            g.write()
            py_compile.compile(g.file_path, doraise=True)
            state = 'OPENS'
        else:
            state = 'BROKEN'
    except Exception as e:
        state, missing, dropped, errors, lost = 'FAILS %s: %s' % (type(e).__name__, str(e).replace('\n', ' ')[:200]), [], [], [], 0
    print('G|%s|%s|%s|%s|missing=%s|lost connections=%d|dropped=%s|errors=%s' % (state, sha[:8], repo.split('/')[1], path, ','.join(missing), lost,
          '; '.join(dropped)[:300], '; '.join(errors)[:420]), flush=True)
sys.exit(0)
