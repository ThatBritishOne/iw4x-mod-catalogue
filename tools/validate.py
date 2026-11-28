#!/usr/bin/env python3
"""Validate this repository's catalogue and local package checksums."""
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
root = Path(__file__).resolve().parents[1]
import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('catalogue', nargs='?', type=Path, default=root / 'catalog.json')
args = parser.parse_args()
catalogue = args.catalogue.resolve()
data = json.loads(catalogue.read_text(encoding='utf-8'))
assert data['schema'] in (1, 2)
ids, folders = set(), set()
for mod in data['mods']:
    assert mod['id'] not in ids and mod['folder'] not in folders
    ids.add(mod['id']); folders.add(mod['folder'])
    kind = mod.get('kind', 'mod')
    assert kind in ('mod', 'camo-library')
    if kind == 'camo-library':
        assert data['schema'] == 2
        assert len(mod['files']) == 1 and mod['files'][0]['path'] == 'library.iwd'
    for file in mod['files']:
        url = urlparse(file['url'])
        assert len(file['sha256']) == 64
        if url.scheme:
            assert url.scheme == 'https', 'Remote files must use HTTPS'
            continue
        target = (catalogue.parent / file['url']).resolve()
        assert target.is_relative_to(catalogue.parent), 'Package path escaped catalogue directory'
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        assert digest == file['sha256'], f'Checksum mismatch: {target}'
print(f"Validated {len(data['mods'])} catalogue entries")
