"""Convert the 2019 bench graphs to GNU Radio 3.10 and replace their retired blocks."""
import os
import sys
from gnuradio import gr
from gnuradio.grc.core import Messages  # noqa: F401
from gnuradio.grc.core.platform import Platform
from gnuradio.grc.converter import flow_graph as conv

platform = Platform(name='port', prefs=gr.prefs(), version=gr.version(),
                    version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
platform.build_library()
SRC = {n: open('smoke/blk/%s.py' % n).read() for n in ('dedisperse', 'detect', 'ratio', 'periodic', 'spectral')}
LONG = 'pulse_sim_10mhz_int16_5ms_period_60dm_1400MHz_center_150ms_long'
HERE = ('"../data/pulse-simulation-2019/"', {'signal': '"signal-int16.bin"', 'noise': '"noise-int16.bin"',
                                             'corr': '"correlation.bin"', 'noise20': '"noise-dedispersed-dm20.bin"'})
THERE = ('"../jupyter/%s"' % LONG, {'signal': '".bin"', 'noise': '"_noise.bin"', 'corr': '"_corr.bin"'})
ROLL, RA = 'dedispersion_oot_dedisperse_roll_0', 'radio_astro_dedispersed_0'
OOT, PER, SPE = 'dedispersion_oot_Pulse_Detection_0', 'radio_astro_Period_Pulse_detection_0', 'radio_astro_Pulse_detection_0'
JOBS = {
    'dual-stream-detection': dict(
        title='Dual-stream pulse detection', dms='[600, 601, 620, 10, 700]',
        files={'blocks_file_source_0': 'signal', 'blocks_file_source_0_1': 'noise'},
        new={ROLL: ('dedisperse_signal', 'dedisperse', dict(dms='dms')), ROLL + '_0': ('dedisperse_noise', 'dedisperse', dict(dms='dms')),
             OOT: ('detect_pulse', 'detect', dict(n_dms='len(dms)', width='25', sigma='2.0'))},
        change={'blocks_vector_to_stream_1_0': dict(num_items='750'), 'blocks_vector_to_stream_1_0_1': dict(num_items='750'),
                'qtgui_time_sink_x_0': dict(size='750*len(dms)'), 'qtgui_time_sink_x_0_2': dict(size='750*len(dms)')}),
    'pipeline-comparison': dict(
        title='Comparison with the notebook pipeline', dms='[600, 601, 602, 603, 604]',
        files={'blocks_file_source_0': 'signal', 'blocks_file_source_0_1': 'noise', 'blocks_file_source_0_0': 'corr'},
        new={ROLL: ('dedisperse_signal', 'dedisperse', dict(dms='dms')), ROLL + '_0': ('dedisperse_noise', 'dedisperse', dict(dms='dms')),
             OOT: ('detect_pulse', 'detect', dict(n_dms='len(dms)', width='25', sigma='2.0'))},
        change={'blocks_vector_to_stream_1_0': dict(num_items='750'), 'blocks_vector_to_stream_1_0_1': dict(num_items='750'),
                'qtgui_time_sink_x_0': dict(size='750*len(dms)')}),
    'full-detection-flowgraph': dict(
        title='Pulse detection with recorded noise', dms='np.linspace(20, 21, dm_number)',
        files={'blocks_file_source_0': 'signal', 'blocks_file_source_0_0': 'noise20'},
        new={RA: ('dedisperse_signal', 'dedisperse', dict(dms='dms')), OOT: ('pulse_ratio', 'ratio', dict(width='25', sigma='2.0'))},
        change={'blocks_vector_to_stream_1_0': dict(num_items='750')},
        drop=['blocks_stream_to_vector_2_1', 'blocks_vector_to_stream_1_0_0'],
        join=[['blocks_stream_to_vector_2_0', '0', 'pulse_ratio', '1'], ['pulse_ratio', '0', 'qtgui_time_sink_x_0_1', '0']]),
    'noise-collection': dict(
        title='Noise recording', dms='[20]',
        files={'blocks_file_source_0_1': 'noise'},
        new={RA + '_0': ('dedisperse_noise', 'dedisperse', dict(dms='dms'))},
        change={'import_0': dict(imports='from datetime import datetime; import os'),
                'prefix': dict(value='os.path.join(os.path.expanduser(os.environ.get("DSPIRA_OUTPUT_DIR", "~")), "noise_")'),
                'recfile': dict(value='prefix + timenow + ".h5"'),
                'radio_astro_hdf5_sink_0': dict(intype='float', vec_length='750', save_toggle='True', pointing='',
                                                notes='Dedispersed noise, one row for each DM')}),
    'pulsar-file-detection': dict(
        title='Periodic pulse detection', dms='list(range(1, DM_number + 1))',
        files={'blocks_file_source_0': 'signal', 'blocks_file_source_0_1': 'noise'},
        new={RA: ('dedisperse_signal', 'dedisperse', dict(dms='dms', f_obs='1420.0')),
             RA + '_0': ('dedisperse_noise', 'dedisperse', dict(dms='dms', f_obs='1420.0')),
             PER: ('detect_periodic', 'periodic', dict(n_dms='DM_number', rate='1/.005', harmonics='3', first='0', time_length='0.15')),
             SPE: ('detect_spectral', 'spectral', dict(n_dms='DM_number', width='25', sigma='.9'))},
        change={'import_0': dict(imports='from datetime import datetime; import os'),
                'prefix': dict(value='os.path.join(os.path.expanduser(os.environ.get("DSPIRA_OUTPUT_DIR", "~")), "spectrum_")'),
                'recfile': dict(value='prefix + timenow + ".h5"'),
                'radio_astro_hdf5_sink_0': dict(intype='float', fname='recfile')}),
    'spectrometer-bench': dict(title='Spectrometer bench', files={'blocks_file_source_0': 'signal'}, new={}, change={}),
}
OUT = {n: [('smoke/bench/%s.grc' % n, HERE)] for n in JOBS}
OUT['dual-stream-detection'].append(('smoke/gr_testbenches/Full_detection_Flowgraph.grc', THERE))
OUT['pipeline-comparison'].append(('smoke/gr_testbenches/Benchtesting.grc', THERE))
OUT['spectrometer-bench'].append(('smoke/gr_testbenches/bench_testing.grc', THERE))
STATE = dict(bus_sink=False, bus_source=False, bus_structure=None, rotation=0, state='enabled')

for name, job in JOBS.items():
    for path, (folder, files) in OUT[name]:
        data = conv.from_xml('smoke/old/%s.grc' % name)
        lost = []
        blocks = {b['name']: b for b in data['blocks']}
        known = platform.blocks
        for b in data['blocks']:
            if b['id'] in known and b['id'] != 'epy_block':
                keys = {p['id'] if isinstance(p, dict) else p for p in getattr(known[b['id']], 'parameters_data', [])}
                lost += ['%s.%s=%s' % (b['name'], k, v) for k, v in b['parameters'].items() if keys and v and k not in keys and k not in ('comment', 'alias', 'affinity', 'maxoutbuf', 'minoutbuf', 'bus_conns')]
        o = data['options']['parameters']
        gid = os.path.basename(path)[:-4].replace('-', '_')
        o.update(id=gid, title=job['title'], author='Andrew Dyck', output_language='python')
        rename = {}
        for old, (new, src, params) in job['new'].items():
            b = blocks[old]
            assert b['id'].startswith(('dedispersion_oot_', 'radio_astro_')), b['id']
            b.update(id='epy_block', name=new, parameters=dict(dict(f_obs='1400.0', bw='10.0', time_length='0.15') if src == 'dedisperse' else {}, **params, _source_code=SRC[src], comment=b['parameters'].get('comment', '')))
            rename[old] = new
        for old, change in job['change'].items():
            for k in change:
                assert k in blocks[old]['parameters'] or blocks[old]['id'].startswith('radio_astro_') or k == 'imports', (old, k, blocks[old]['parameters'])
            blocks[old]['parameters'].update(change)
        for old, key in job['files'].items():
            blocks[old]['parameters']['file'] = 'data_path + ' + files[key]
        gone = job.get('drop', []) + (['dms'] if 'dms' in blocks else [])
        if name not in ('noise-collection', 'pulsar-file-detection'):
            assert 'datetime' in blocks['import_0']['parameters'].get('imports', blocks['import_0']['parameters'].get('import', '')), blocks['import_0']
            gone += ['prefix', 'timenow', 'recfile', 'import_0']
        for b in data['blocks']:
            if b['parameters'].get('comment') == 'mhlcyilc':
                b['parameters']['comment'] = ''
        data['blocks'] = [b for b in data['blocks'] if b['name'] not in gone]
        links = [[rename.get(c[0], c[0]), c[1], rename.get(c[2], c[2]), c[3]] for c in data['connections']]
        data['connections'] = [c for c in links if c[0] not in gone and c[2] not in gone] + job.get('join', [])
        spot = blocks['vec_length']['states']['coordinate']
        extra = [('data_path', folder, 'Run this from the folder that holds the flowgraph.')] + ([('dms', job['dms'], 'Dispersion measures to try, in pc/cm^3')] if 'dms' in job else [])
        for k, (n, v, c) in enumerate(extra):
            assert n not in blocks or n in gone, n
            data['blocks'].append(dict(name=n, id='variable', parameters=dict(value=v, comment=c), states=dict(STATE, coordinate=SPOT[name][k] if 'SPOT' in globals() else [spot[0], spot[1] + 100 * (k + 1)])))
        fg = platform.make_flow_graph()
        fg.import_data(data)
        fg.grc_file_path = os.path.abspath(path)
        fg.rewrite()
        fg.validate()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        platform.save_flow_graph(path, fg)
        again = platform.make_flow_graph(path)
        again.grc_file_path = os.path.abspath(path)
        again.rewrite()
        again.validate()
        print('P|%s|valid %s, reopened %s|blocks %d|connections %d of %d' % (path, fg.is_valid(), again.is_valid(), len(again.blocks), len(again.connections), len(data['connections'])))
        for e, m in again.iter_error_messages():
            print('P|%s|ERROR %s: %s' % (path, getattr(e, 'name', e), ' '.join(str(m).split())))
        for x in lost:
            print('P|%s|not carried over: %s' % (path, x[:150]))
        if again.is_valid():
            g = platform.Generator(again, os.path.dirname(os.path.abspath(path)))
            g.write()
print('P|done with', 'recorder' if 'radio_astro_hdf5_sink' in platform.blocks else 'no recorder', file=sys.stdout)
