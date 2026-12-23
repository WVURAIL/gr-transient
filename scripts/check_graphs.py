#!/usr/bin/env python3
"""Generate the bench graphs with GNU Radio. The graphs are not run.

noise-collection.grc needs the HDF5 recorder from gr-rail. If gr-rail is not
installed, set GRC_BLOCKS_PATH to the grc folder of a copy of it.
"""

from pathlib import Path
import sys
import tempfile

from gnuradio import gr
from gnuradio.grc.core.platform import Platform

BENCH = Path(__file__).resolve().parents[1] / 'examples/transients/bench'


def generate(platform, path):
    """Open a graph, generate its program and check the syntax."""
    graph = platform.make_flow_graph(str(path))
    if len(graph.connections) != len(platform.parse_flow_graph(str(path))['connections']):
        raise ValueError('A connection leads to a block that is not there.')
    for block in graph.blocks:
        if block.key.startswith('radio_astro_'):
            raise ValueError(f'{block.key} is an old name. gr-rail has the new one.')
        if block.is_dummy_block and block.state != 'disabled':
            raise ValueError(f'{block.key} is not defined. Install gr-rail or set GRC_BLOCKS_PATH.')
    graph.rewrite()
    graph.validate()
    if not graph.is_valid():
        raise ValueError('\n'.join(graph.get_error_messages()))
    with tempfile.TemporaryDirectory() as folder:
        generator = platform.Generator(graph, folder)
        generator.write()
        program = Path(generator.file_path)
        compile(program.read_text(), program.name, 'exec')


def check(platform, path, label):
    try:
        generate(platform, path)
    except (ValueError, SyntaxError) as error:
        print('FAIL', label, error)
        return False
    print('PASS', label)
    return True


def main():
    print('GNU Radio', gr.version())
    platform = Platform(version=gr.version(), prefs=gr.prefs(),
                        version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
    platform.build_library()
    graphs = sorted(BENCH.glob('*.grc'))
    results = [check(platform, path, path.name) for path in graphs]
    for name in [name for name in platform.blocks if name.startswith('rail_')]:
        platform.blocks.pop(name)    # as on a computer without gr-rail
    results += [check(platform, path, path.name + ' without gr-rail')
                for path in graphs if path.name != 'noise-collection.grc']
    return not (results and all(results))


if __name__ == '__main__':
    sys.exit(main())
