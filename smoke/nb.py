import nbformat, nbclient, sys, warnings
nb = nbformat.read('interferometry-python3.ipynb', 4); nbformat.validate(nb)
# after the page is loaded, move both sliders the way a reader would
nb.cells.append(nbformat.v4.new_code_cell("slider.value = 150\nprint('frequency slider moved to', slider.value)"))
c = nbclient.NotebookClient(nb, timeout=300, kernel_name='python3'); c.execute()
fig = err = 0
for i, x in enumerate(nb.cells):
    for o in x.get('outputs', []):
        if o.output_type == 'error' or o.get('name') == 'stderr': err += 1; print('N|cell', i, str(o)[:300])
        fig += 'image/png' in o.get('data', {})
w = nb.metadata.get('widgets', {}).get('application/vnd.jupyter.widget-state+json', {}).get('state', {})
outs = [s['state'].get('outputs', []) for s in w.values() if s['model_name'] == 'OutputModel']
print('N|figures in cells', fig, 'errors', err, '| interactive panels', len(outs), [[(o['output_type'], (o.get('text') or '').strip()[:60], 'image' if 'image/png' in o.get('data', {}) else '') for o in p] for p in outs])
