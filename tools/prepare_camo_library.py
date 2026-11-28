#!/usr/bin/env python3
"""Prepare one optional 72-camo library for the external camo configurator.

Input is the output of import_camos.py. Installation keeps these assets separate
from the game. Configure writes eight chosen replacements and requires a restart.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from import_camos import SETS, SLOTS


def digest(data):
    return hashlib.sha256(data).hexdigest()


def prepare(source, output):
    source, output = Path(source), Path(output)
    if output.exists():
        raise ValueError('Choose a new output directory; existing files are never overwritten.')
    original = json.loads((source / 'manifest.json').read_text(encoding='utf-8'))
    banks = {bank['id']: bank for bank in original['sets']}
    if len(original['sets']) != len(SETS) or set(banks) != {bank.lower() for bank in SETS}:
        raise ValueError('Expected exactly the nine sets from the Micro pack.')
    expected = {f'images/weapon_camo_{menu}{slot}.iwi'
                for menu in ('', 'menu_') for slot in SLOTS}
    images, entries = {}, []
    for bank, title in SETS.items():
        bank_id = bank.lower()
        archive = source / f'{bank_id}.iwd'
        if digest(archive.read_bytes()) != banks[bank_id]['sha256']:
            raise ValueError(f'Source archive checksum mismatch: {archive}')
        with zipfile.ZipFile(archive) as package:
            if len(package.infolist()) != len(expected) or set(package.namelist()) != expected:
                raise ValueError(f'Unexpected source images: {archive}')
            for slot, label in SLOTS.items():
                image = f'iw4x_camos/micro/{bank_id}/{slot}'
                preview = f'iw4x_camos/micro/{bank_id}/menu_{slot}'
                hashes = {}
                for prefix, name in (('', image), ('menu_', preview)):
                    info = package.getinfo(f'images/weapon_camo_{prefix}{slot}.iwi')
                    if not 32 <= info.file_size <= 8 * 1024 * 1024:
                        raise ValueError(f'Unsupported image size: {info.filename}')
                    data = package.read(info)
                    if not data.startswith(b'IWi'):
                        raise ValueError(f'Invalid IWI header: {info.filename}')
                    path = f'images/{name}.iwi'
                    if path in images:
                        raise ValueError(f'Duplicate asset name: {path}')
                    images[path] = data
                    hashes['image' if not prefix else 'preview'] = digest(data)
                entries.append({
                    'id': f'micro/{bank_id}/{slot}',
                    'name': f'{title} / {label} replacement',
                    'group': title, 'sourceSlot': slot,
                    'image': image, 'preview': preview, 'sha256': hashes,
                })
                thumbnail = (source / f'{bank_id}-{slot}.png').read_bytes()
                if not thumbnail.startswith(b'\x89PNG\r\n\x1a\n'):
                    raise ValueError('Invalid thumbnail PNG')
                thumbnail_path = f'previews/micro/{bank_id}/{slot}.png'
                images[thumbnail_path] = thumbnail
                entries[-1]['thumbnail'] = thumbnail_path
                hashes['thumbnail'] = digest(thumbnail)
    manifest = {
        'schema': 1, 'kind': 'iw4x-camo-library', 'id': 'micro-ultimate',
        'name': "Micro's Ultimate IW4x Camo Pack", 'author': 'Micro / respective texture creators',
        'configurator': 'camo-library-v1',
        'defaults': {slot: f'micro/bo2/{slot}' for slot in SLOTS},
        'sourceArchiveSha256': original['sourceArchiveSha256'],
        'camos': entries,
    }
    manifest_bytes = (json.dumps(manifest, indent=2) + '\n').encode('utf-8')
    output.mkdir(parents=True)
    target = output / 'micro-camo-library.iwd'
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as package:
        for name, data in [*images.items(), ('iw4x/camos/library.json', manifest_bytes)]:
            info = zipfile.ZipInfo(name, (2021, 3, 27, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            package.writestr(info, data)
    (output / 'micro.json').write_bytes(manifest_bytes)
    (output / 'SHA256SUMS').write_text(f'{digest(target.read_bytes())}  {target.name}\n', encoding='ascii')
    catalogue = {'schema': 2, 'mods': [{
        'id': 'micro-ultimate', 'folder': 'micro_ultimate', 'kind': 'camo-library',
        'name': "Camo Selector: Micro's Ultimate Pack", 'version': '1.0.0',
        'author': manifest['author'], 'category': 'Client-side camos',
        'license': 'Third-party assets; redistribution permission not supplied',
        'description': 'Browse 72 camos in a separate configuration window and assign eight favourites to Create a Class.',
        'instructions': 'Install, then choose Configure. Close IW4x, assign your camos and press Apply. Start IW4x again to select those eight camos in Create a Class. No custom client is required.',
        'files': [{'path': 'library.iwd', 'url': target.name, 'sha256': digest(target.read_bytes())}],
    }]}
    (output / 'catalog.json').write_text(json.dumps(catalogue, indent=2) + '\n', encoding='utf-8')
    print(f'Prepared {len(entries)} camos / {len(images)} unique images: {target}')
    print('Prepared one optional Catalogue entry with an external Configure action.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Directory produced by import_camos.py')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    prepare(args.source, args.output)
