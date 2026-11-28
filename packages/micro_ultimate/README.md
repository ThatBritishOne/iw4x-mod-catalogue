# Camo Selector: Micro's Ultimate Pack

An optional 72-camo library for the launcher's external configuration window.
No custom IW4x client is required.

1. Install this package through **Mods > Catalogue** in a launcher version with
   `camo-library` support.
2. Choose **Configure** and assign a favourite camo to each of the eight stock slots.
3. Close IW4x before pressing **Apply camos**, then start the game again.
4. Choose the corresponding slot in the normal Create a Class menu.

Installing the library alone changes no textures. Apply creates one managed
replacement archive in `userraw`; Restore originals or uninstalling the active
library removes it. Normal unlock requirements remain in effect. Shared stock
slots can change other weapons on your screen, and server assets may take
precedence. Appearance and server compatibility still need a real IW4x check.

## Package files

- `micro-camo-library.iwd`: the single download, installed as `library.iwd` under
  the game's `camo-packs/micro_ultimate` directory.
- `micro.json`: a readable copy of the embedded `iw4x/camos/library.json` manifest.
- `SHA256SUMS`: the archive checksum, also recorded in the root `catalog.json`.

The archive contains 72 weapon textures, 72 in-game menu textures, 72 PNG
thumbnails and its manifest. All images have unique library names until Apply
generates the eight selected stock-slot replacements. No executable, DLL or
server script is included.

## Source and attribution

Prepared from the user-supplied **Micro's Ultimate IW4x Camo Pack.rar**.
Original showcase: https://www.youtube.com/watch?v=Xkx1gQmvytg
Creator link supplied in the archive: https://www.twitter.com/ShakeMW3

Source archive SHA-256:
`0215353b88d76952a843c6cdae40189d5965f81b6499ab7a9b465acdb8df7f05`

Textures and previews remain the work of Micro and their respective creators.
The supplied instructions do not specify a redistribution licence. These assets
are not covered by this repository's GPL licence; redistribution permission must
be established before publishing them. Moving them into this local repository
does not publish them.

## Rebuilding

From the catalogue repository root, use new output directories:

```powershell
python tools/import_camos.py "C:\path\Micro's Ultimate IW4x Camo Pack.rar" artifacts/micro-source
python tools/prepare_camo_library.py artifacts/micro-source artifacts/micro-rebuilt
python tools/validate.py artifacts/micro-rebuilt/catalog.json
```

The importer excludes the EXE/DLL tools in the original archive. The launcher
repository owns the generic installer/configurator and its tests; this repository
owns the asset package, catalogue metadata and preparation tools.
