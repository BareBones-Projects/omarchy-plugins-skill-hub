# Installation and recovery — Omarchy Skill Hub v0.5.0

Requirement: **Omarchy Quattro (4.5/4.6+)**, `omarchy-shell`, Python 3, and a user session. No root privileges required. This is a native bar widget and popup; it does not open a browser.

## Install from GitHub after main is updated

```bash
omarchy plugin add https://github.com/BareBones-Projects/omarchy-plugins-skill-hub.git --enable
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/install.sh
omarchy-shell shell rescanPlugins
```

The marketplace clones the QML widget but **does not run the Python backend installer**. The second command installs the per-user backend and desktop launcher. The icon appears in the application launcher; clicking the `[ SKILLS ]` bar button summons the same native popup.

## Verify on the actual desktop

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/doctor.sh
omarchy plugin validate ~/.config/omarchy/plugins/barebones.skill-hub
qmllint -I "$OMARCHY_PATH/shell" ~/.config/omarchy/plugins/barebones.skill-hub/{BarWidget,Panel}.qml
omarchy-shell shell summon barebones.skill-hub '{}'
```

If the panel fails to render, inspect `qs log -p "$OMARCHY_PATH/shell" --tail 100`. Tests in GitHub Actions cannot exercise a running Wayland/Omarchy shell.

## Reinstall after an earlier version

Install via the commands above; v0.5.0 automatically disables and removes the old v0.2 systemd service. It preserves `~/.config/omarchy-skill-hub` and the skill database under `~/.local/share/omarchy-skill-hub/skills.sqlite3`.

## Uninstall

```bash
bash ~/.config/omarchy/plugins/barebones.skill-hub/bin/uninstall.sh
omarchy plugin remove barebones.skill-hub
```

The application runtime, icon, and launcher are removed; your skill database and private provider credentials remain. Removing user records is a separate, irreversible action.
