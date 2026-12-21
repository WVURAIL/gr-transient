import json, sys, time
from jupyter_client.manager import start_new_kernel
nb = json.load(open('interferometry-python3.ipynb')); km, kc = start_new_kernel(kernel_name='python3'); slow = []; T = time.time()
def wait(mid, limit=60):
    t = time.time(); img = err = 0; txt = ''
    while True:
        m = kc.get_iopub_msg(timeout=limit)
        if m['parent_header'].get('msg_id') != mid: continue
        c = m['content']; img += 'image/png' in c.get('data', {}); err += m['msg_type'] == 'error'
        if m['msg_type'] == 'stream': txt += c['text']
        if m['msg_type'] == 'comm_open' and c['data']['state'].get('_model_name') == 'IntSliderModel': sliders.append(c['comm_id'])
        if m['msg_type'] == 'status' and c['execution_state'] == 'idle': return time.time() - t, img, err, txt.strip()[:40]
sliders = []; r = []
for c in nb['cells']:
    if c['cell_type'] == 'code': r.append(wait(kc.execute(''.join(c['source']))))
out = ['slowest cell %.1f s, errors %d' % (max(x[0] for x in r), sum(x[2] for x in r))]
for s, v in zip(sliders, (1102, 150)):
    m = kc.session.msg('comm_msg', {'comm_id': s, 'data': {'method': 'update', 'state': {'value': v}, 'buffer_paths': []}}); kc.shell_channel.send(m)
    w = wait(m['header']['msg_id']); out.append('slider to %d: %.1f s, %d plot, says %r, errors %d' % (v, w[0], w[1], w[3], w[2]))
print('N|raw', sys.argv[1], '|', ' | '.join(out), flush=True); km.shutdown_kernel(now=True)
