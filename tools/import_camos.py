#!/usr/bin/env python3
"""Stage Micro's texture pack for prepare_camo_library.py.

Only known image files are read. No executable or instructions from the archive
are executed. This does not install anything into a game or publish the assets.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

SETS = {
    'BO2': 'Black Ops II', 'BO3': 'Black Ops III', 'CW': 'Black Ops Cold War',
    'GHOSTS': 'Ghosts', 'IW': 'Infinite Warfare', 'MW': 'Modern Warfare',
    'MW3': 'Modern Warfare 3', 'MWR': 'Modern Warfare Remastered', 'WW2': 'WWII',
}
SLOTS = {
    'desert': 'Desert', 'woodland': 'Woodland', 'digital': 'Digital',
    'red_urban': 'Urban', 'blue_tiger': 'Blue Tiger', 'red_tiger': 'Red Tiger',
    'arctic': 'Arctic', 'orange_fall': 'Fall',
}


def build(archive, output):
    output = Path(output)
    if output.exists():
        raise ValueError('Choose a new output directory; existing assets are never overwritten.')
    expected = [f'{bank}/weapon_camo_{menu}{slot}.{ext}'
                for bank in SETS for slot in SLOTS
                for menu in ('', 'menu_') for ext in ('iwi', 'png')]
    entries = subprocess.check_output(['tar', '-tf', str(archive)], text=True).splitlines()
    for name in expected:
        if entries.count(name) != 1:
            raise ValueError(f'Missing or duplicate image: {name}')
    with tempfile.TemporaryDirectory(prefix='iw4x-camos-') as folder:
        subprocess.run(['tar', '-xf', str(archive), '-C', folder, *expected], check=True)
        source = Path(folder)
        # Validate all input before creating output.
        for name in expected:
            image = source / name
            if image.is_symlink() or not image.is_file() or not image.resolve().is_relative_to(source.resolve()):
                raise ValueError(f'Image must be a regular file: {name}')
            data = image.read_bytes()
            magic = b'IWi' if name.endswith('.iwi') else b'\x89PNG\r\n\x1a\n'
            if not data.startswith(magic):
                raise ValueError(f'Invalid image header: {name}')
        output.mkdir(parents=True)
        packs = []
        for bank, title in SETS.items():
            pack_id = bank.lower()
            for slot in SLOTS:
                (output / f'{pack_id}-{slot}.png').write_bytes(
                    (source / bank / f'weapon_camo_menu_{slot}.png').read_bytes())
            target = output / f'{pack_id}.iwd'
            with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as package:
                for slot in SLOTS:
                    for menu in ('', 'menu_'):
                        name = f'weapon_camo_{menu}{slot}.iwi'
                        info = zipfile.ZipInfo(f'images/{name}', (2021, 3, 27, 0, 0, 0))
                        info.compress_type = zipfile.ZIP_DEFLATED
                        package.writestr(info, (source / bank / name).read_bytes())
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            packs.append({'id': pack_id, 'name': title, 'sha256': digest, 'slots': SLOTS})
        (output / 'manifest.json').write_text(json.dumps({
            'schema': 1, 'author': 'Micro', 'name': "Micro's Ultimate IW4x Camo Pack",
            'sourceArchiveSha256': hashlib.sha256(Path(archive).read_bytes()).hexdigest(),
            'sets': packs,
        }, indent=2) + '\n', encoding='utf-8')
    print(f'Prepared {len(SETS)} sets / {len(SETS) * len(SLOTS)} camos in {output}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    build(args.archive, args.output)
