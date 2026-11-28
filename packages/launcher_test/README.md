# Launcher Test 1.0.0

A tiny GPL-3.0-or-later demonstration package by the IW4x launcher contributors.
It changes no gameplay settings, progression, weapons, stats or game files.

1. Install from the launcher's Mods > Catalogue page.
2. Enable Launcher Test and press Play (install the selected client first if needed).
3. Start a private match, choose a team and spawn.
4. You should see "Launcher Test is active" and a short confirmation message.
5. Quit the game, disable the mod in the launcher and repeat the private match.
   The messages should no longer appear.

The GSC script runs on the match host. This is a private-match test, not a
client-side overlay for public servers. Server Join uses the server's mod.
The script uses IW4x's scripts/mp loader and its init entry point.
No mod.ff, compiled assets or proprietary game assets are required.

Source: scripts/mp/launcher_test.gsc. Engine references:
https://github.com/iw4x/iw4x-client/blob/main/src/Components/Modules/GSC/Script.cpp
https://github.com/iw4x/iw4x-client/blob/main/src/Components/Modules/ModList.cpp

The launcher package tests verify installation and process arguments. A real
private match is needed to confirm the message in each installed client version.
