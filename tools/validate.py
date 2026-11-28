#!/usr/bin/env python3
"""Validate this repository's catalogue and local package checksums."""
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
root = Path(__file__).resolve().parents[1]
data = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
assert data['schema'] == 1
ids, folders = set(), set()
for mod in data['mods']:
    assert mod['id'] not in ids and mod['folder'] not in folders
    ids.add(mod['id']); folders.add(mod['folder'])
    for file in mod['files']:
        url = urlparse(file['url'])
        assert len(file['sha256']) == 64
        if url.scheme:
            assert url.scheme == 'https', 'Remote files must use HTTPS'
            continue
        target = (root / file['url']).resolve()
        assert target.is_relative_to(root), 'Package path escaped repository'
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        assert digest == file['sha256'], f'Checksum mismatch: {target}'
print(f"Validated {len(data['mods'])} catalogue entries")
