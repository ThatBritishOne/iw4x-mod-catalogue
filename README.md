# IW4x Mod Catalogue

The community mod catalogue for the IW4x Launcher.

Browse available mods, view package information, and install or manage them directly from the launcher. Catalogue updates are delivered independently of launcher releases.

## Features

- Mod descriptions, authors and version information
- Downloads verified with SHA-256 checksums
- Cached catalogue browsing when offline
- Installation that preserves existing mod folders
- Uninstall protection for modified files

## Launcher Test

A small demonstration mod that displays a confirmation message when a player spawns in a private match.

It does not change gameplay, progression or player stats. In-game compatibility validation is ongoing.

## Project scope

This repository contains catalogue metadata and redistributable mod packages. It does not include the IW4x client or proprietary Modern Warfare 2 game assets.

Individual mods retain their respective licences and attribution.

## Optional Camo Selector

The selector is an optional Catalogue download, with a separate **Configure**
window in the launcher. The IW4x client remains unchanged. Install the library,
choose Configure, browse all 72 camos and assign eight favourites to the existing
Create a Class slots. Close IW4x, press Apply, then start IW4x again.

Installation alone changes no textures. The library stays in `camo-packs/`,
outside the game's asset search path. Apply builds one managed archive in
`userraw`, including matching in-game preview textures. Saved choices survive
launcher restarts. Restore originals removes that archive; uninstalling the
active library also restores its textures. Base game files, progression and the
selected full mod are preserved. Other weapons using the same camo slot can
also look different locally. Server assets may override these replacements.

Prepare the user-supplied Micro archive locally:

```powershell
python tools/import_camos.py "C:\path\Micro's Ultimate IW4x Camo Pack.rar" artifacts/micro-camos
python tools/prepare_camo_library.py artifacts/micro-camos artifacts/micro-configurable-library
python tools/validate.py artifacts/micro-configurable-library/catalog.json
```

Requires Python 3.10+ and a `tar` implementation with RAR support (included in
current Windows installations). Both output directories must be new. Only
allowlisted IWI/PNG data is read; the supplied EXE/DLL tools are not used.

The generated schema 2 catalogue contains one `camo-library` package, with all
72 camos and thumbnails in one `library.iwd` download. This requires the updated
launcher's Configure support, but no custom IW4x build. The first importer stages
source images and checksums; the library builder creates the single installable
package and catalogue entry. The old fixed-set installer is no longer included.

The prepared package, manifest, checksums and attribution are in
[`packages/micro_ultimate`](packages/micro_ultimate/README.md). The root
`catalog.json` contains its schema 2 entry alongside Launcher Test. Intermediate
files and local verification output stay in ignored `artifacts/`.

The launcher repository contains the generic installer, configuration window
and tests; this repository contains the camo assets, metadata and build tools.
The supplied pack has no redistribution licence in its instructions; obtain the
creators' permission before publishing assets. These changes are local and have
not been pushed. A real IW4x session is required to verify appearance, Create a
Class previews and compatibility with the target servers.

## Licence

Original catalogue tooling and Launcher Test are licensed under GPL-3.0-or-later. See [LICENSE.md](LICENSE.md).

## Earlier in-game selector investigation

A custom in-game list of all 72 choices would require client integration.
That approach was investigated and is not the implemented design. The external
configurator instead generates eight stock-name replacements before the next
start, keeping the normal client and Create a Class menu. Asset names in the
installed library remain unique until Apply generates those replacements.
