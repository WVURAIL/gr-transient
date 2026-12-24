#!/usr/bin/env python3
"""Check the links and pictures in the documents that point to files in this repository."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HERE = 'https://github.com/WVURAIL/transient-search/blob/main/'


def documents():
    """Yield each document with its text. Notebooks have it in their Markdown cells."""
    for path in sorted(ROOT.rglob('*.md')):
        yield path, path.read_text()
    for path in sorted(ROOT.glob('notebooks/*.ipynb')):
        cells = json.loads(path.read_text())['cells']
        yield path, '\n'.join(''.join(c['source']) for c in cells if c['cell_type'] == 'markdown')


def main():
    links, errors, shown = 0, [], set()
    for path, text in documents():
        for href in re.findall(r'\]\(([^)\s]+)\)', text):
            if href.startswith(HERE):
                target = ROOT / unquote(urlsplit(href[len(HERE):]).path)
            elif urlsplit(href).scheme or href.startswith('#'):
                continue
            else:
                target = path.parent / unquote(urlsplit(href).path)
            links += 1
            shown.add(target.resolve())
            if not target.exists():
                errors.append(f'{path.relative_to(ROOT)}: no such file: {href}')
    for picture in sorted((ROOT / 'docs/images').iterdir()):
        if picture.resolve() not in shown:
            errors.append(f'{picture.relative_to(ROOT)}: no document shows this picture')
    print('\n'.join(errors) or f'All {links} links to files work, and every picture is used.')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
