import nbformat, nbclient, sys, time, os
from nbclient.exceptions import CellTimeoutError
nb = nbformat.read('interferometry-python3.ipynb', 4); nbformat.validate(nb); T = time.time()
say = lambda *a: print('N|%5.1f s' % (time.time() - T), *a, flush=True)
if sys.argv[1] == 'move': nb.cells.append(nbformat.v4.new_code_cell("slider.value = 150\nprint('frequency slider moved to', slider.value)"))
c = nbclient.NotebookClient(nb, timeout=45, kernel_name='python3')
with c.setup_kernel():
    for i, x in enumerate(nb.cells):
        if x.cell_type != 'code': continue
        try: c.execute_cell(x, i)
        except CellTimeoutError: say('cell', i, 'STUCK:', x.source[-160:]); break
        k = [o.get('name') or o.output_type for o in x.outputs]; say('cell', i, 'images', sum('image/png' in o.get('data', {}) for o in x.outputs), k)
    for m, w in c.widget_registry.items() if hasattr(c, 'widget_registry') else []: pass
    s = [v for v in c.widget_state.values() if v.get('_model_name') == 'OutputModel']
    say('panels', [[(o['output_type'], (o.get('text') or '').strip()[:40], 'image' if 'image/png' in o.get('data', {}) else '') for o in v.get('outputs', [])] for v in s])
    os._exit(0)
