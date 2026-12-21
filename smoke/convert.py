"""Convert the five GNU Radio 3.7 graphs to 3.10 with the current radio blocks, then generate their programs."""
import os
import sys
from gnuradio import gr
from gnuradio.grc.core import Messages
from gnuradio.grc.core.platform import Platform
from gnuradio.grc.converter import flow_graph as conv

COMMON = dict(affinity='', alias='', comment='', maxoutbuf='0', minoutbuf='0')


def rsp1a(gaps):
    return dict(COMMON, AGC='False', agc_set_point='-30', bandwidth='8000e3', biasT='bool(BiasOn)', center_freq='Frequency',
                dab_notch_filter='bool(DabNotch)', dc_offset_mode='bool(DcOffsetMode)', debug_mode='bool(DebugOn)', freq_corr='0',
                if_gRdB='IF_attn', iq_balance_mode='bool(IQMode)', output_type='fc32', rf_gR_mode='LNA', rf_gRLNA='int(Gain1)',
                rf_notch_filter='bool(BroadcastNotch)', rsp_selector='', sample_rate='Bandwidth',
                sample_sequence_gaps_check=str(gaps), show_gain_changes='True')


RADIO = {
    'sdrplay_rsp1a_source': ('sdrplay3_rsp1a', 'sdrplay3_rsp1a_0', None),
    'pluto_source': ('soapy_plutosdr_source', 'soapy_plutosdr_source_0',
                     dict(COMMON, agc='False', bandwidth='20e6', center_freq='Frequency', dev_args='', gain='Gain1',
                          samp_rate='Bandwidth', type='fc32')),
    'pluto_sink': ('soapy_plutosdr_sink', 'soapy_plutosdr_sink_0',
                   dict(COMMON, bandwidth='20e6', center_freq='Frequency+Offset', dev_args='', gain='89.0 - Attn1',
                        samp_rate='Bandwidth', type='fc32',
                        comment='The Pluto driver takes a gain of 0 to 89 dB, where 89 is no attenuation.')),
}
platform = Platform(name='convert', prefs=gr.prefs(), version=gr.version(),
                    version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
platform.build_library()
Messages.register_messenger(lambda m: print('NOTE|message|' + m.strip()) if m.strip() else None)
os.makedirs('smoke/out', exist_ok=True)
bad = 0
for f in sys.argv[1:]:
    name = os.path.basename(f)[:-4]
    data = conv.from_xml(f)
    data['options']['parameters']['id'] = name
    renamed = {}
    for b in data['blocks']:
        p = b['parameters']
        if b['id'] == 'rtlsdr_source':        # gr-osmosdr's general source block, with the same settings
            b['id'] = 'osmosdr_source'
        elif b['id'] in RADIO:
            new, inst, params = RADIO[b['id']]
            renamed[b['name']] = inst
            b['id'], b['name'] = new, inst
            b['parameters'] = params or rsp1a(name == 'nsf_detect_90')
        elif b['id'] in ('radio_astro_ra_event_sink', 'radio_astro_ra_event_log'):   # these blocks take Hz
            assert p.pop('sample_rate').startswith('Bandwidth')
            p['bandwidth'] = 'Bandwidth'
            if 'frequency' in p:
                p['frequency'] = 'Frequency'
        elif b['id'] == 'radio_astro_detect':
            assert p['t_int'] == 'fftsize*1.e-6/Bandwidth'
            p['t_int'] = 'fftsize/Bandwidth'
        elif b['id'] == 'radio_astro_ra_vmedian':
            p['decimate'] = p.pop('vdecimate')
        elif b['id'] == 'radio_astro_vmedian':
            p['vec_length'], p['n'] = p.pop('vlen'), p.pop('vdecimate')
        elif b['name'] == 'Gain1s' and name.startswith(('nsf_detect_90', 'nsf_watch_90')):
            print('NOTE|%s|Gain1s default was %s' % (name, p['value']))
            p['value'] = '0.'
    for c in data['connections']:
        for i in (0, 2):
            c[i] = renamed.get(c[i], c[i])
    fg = platform.make_flow_graph()
    fg.grc_file_path = os.path.abspath(f)
    fg.import_data(data)
    # settings that the 3.10 blocks do not know would be dropped without a message, so look for them
    for b in data['blocks']:
        g = fg.get_block(b['name'])
        if g.is_dummy_block:
            print('NOTE|%s|MISSING BLOCK %s' % (name, b['id']))
            bad += 1
        lost = {k: v for k, v in b['parameters'].items() if k not in g.params and v and k not in ('_enabled',)}
        if lost:
            print('NOTE|%s|dropped from %s (%s): %s' % (name, b['name'], b['id'], lost))
    if len(fg.connections) != len(data['connections']):
        print('NOTE|%s|connections %d of %d' % (name, len(fg.connections), len(data['connections'])))
        bad += 1
    fg.rewrite()
    fg.validate()
    for e in fg.iter_error_messages():
        print('NOTE|%s|ERROR %s: %s' % (name, e[0], str(e[1]).replace('\n', ' ')[:200]))
        bad += 1
    out = 'smoke/out/%s.grc' % name
    platform.save_flow_graph(out, fg)
    copy = {'nsf_detect_60_histogram': 'NsfDetectHist60', 'nsf_detect_60_log': 'NsfDetectLog60', 'vector_demo_complex': 'vectordemo_c'}[name]
    text = open(out).read()                 # the same graph under its gr-radio_astro name
    assert text.count('\n    id: %s\n' % name) == 1
    open('smoke/out/%s.grc' % copy, 'w').write(text.replace('\n    id: %s\n' % name, '\n    id: %s\n' % copy))
    g = platform.make_flow_graph(os.path.abspath(out))       # generate from the saved file, as Companion would
    g.rewrite()
    g.validate()
    print('NOTE|%s|valid %s, %d blocks, %d connections' % (name, g.is_valid(), len(g.blocks), len(g.connections)))
    if g.is_valid():
        platform.Generator(g, os.path.abspath('smoke/out')).write()
sys.exit(bool(bad))
