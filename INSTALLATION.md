<!--
BareBones Projects | CULTURE BY CONCEPT
Designed by: Justin Levesque-Welsch
SPDX-FileCopyrightText: 2026 BareBones Projects
SPDX-License-Identifier: MIT
-->
# Installation and recovery — Omarchy Skill Hub v0.4.0

Requirement: **Omarchy with the Quattro plugin API**, omarchy-shell, Python 3.10+, and a user session. No root privileges required. This is a native bar widget and popup, not a browser.

## Install from GitHub

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/install.sh
omarchy-shell shell rescanPlugins
```

The marketplace clones the QML widget but **does not run the Python backend installer**. The second command installs the per-user backend and desktop launcher. The icon appears in the application launcher; clicking the [ SKILLS ] bar button opens the native popup.

## Verify on the actual desktop

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/doctor.sh
omarchy plugin validate ~/.config/omarchy/plugins/barebones.skill-hub
qmllint -I "$OMARCHY_PATH/shell" ~/.config/omarchy/plugins/barebones.skill-hub/{BarWidget,Panel}.qml
omarchy-shell shell summon barebones.skill-hub '{}'
```

If the panel fails to render, inspect `qs log -p "$OMARCHY_PATH/shell" --tail 100`. GitHub CI has no running Omarchy/Wayland shell.

## Reinstall after an earlier version

Install again as above. v0.4 automatically disables and removes the old v0.2 systemd service; app config at `~/.config/omarchy-skill-hub` and the SQLite database in `~/.local/share/omarchy-skill-hub/skills.sqlite3` survive.

## Uninstall

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/uninstall.sh
omarchy plugin remove barebones.skill-hub
```

The runtime, icon, and launcher are removed. User data and provider credentials are retained.
