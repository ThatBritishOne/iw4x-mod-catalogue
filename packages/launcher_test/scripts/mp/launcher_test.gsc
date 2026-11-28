// Copyright (c) the IW4x authors (see the AUTHORS file).
// SPDX-License-Identifier: GPL-3.0-or-later
// A visible, non-gameplay test for the launcher's mod package flow.
init()
{
    level thread launcherTestConnections();
}

launcherTestConnections()
{
    for (;;)
    {
        level waittill("connected", player);
        player thread launcherTestSpawn();
    }
}

launcherTestSpawn()
{
    self endon("disconnect");
    self waittill("spawned_player");
    wait 1;
    self iprintlnbold("^2Launcher Test^7 is active");
    self iprintln("^7Installed and enabled through the IW4x Launcher.");
}
