#!/usr/bin/env bash
# © 2026 BareBones Projects®. All rights reserved.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CFG="${XDG_CONFIG_HOME:-$HOME/.config}"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
DEST="$DATA/omaskills-manager/runtime"
BIN="$HOME/.local/bin"
(cd "$SRC" && /usr/bin/python -m app.migration)
if command -v systemctl >/dev/null 2>&1; then
 systemctl --user disable --now omarchy-skill-hub.service >/dev/null 2>&1 || true
fi
rm -f "$CFG/systemd/user/omarchy-skill-hub.service"
if command -v systemctl >/dev/null 2>&1; then systemctl --user daemon-reload >/dev/null 2>&1 || true; fi
mkdir -p "$DEST" "$DATA/applications" "$DATA/icons/hicolor/scalable/apps" "$BIN" "$CFG/omaskills-manager"
cp -R "$SRC/app" "$SRC/catalog" "$DEST/"
for name in omaskills-manager omaskills-managerctl omaskills-browser-host; do install -m755 "$SRC/bin/$name" "$BIN/$name"; done
install -m644 "$SRC/assets/omaskills-manager.svg" "$DATA/icons/hicolor/scalable/apps/omaskills-manager.svg"
cat > "$DATA/applications/omaskills-manager.desktop" <<EOT
[Desktop Entry]
Type=Application
Name=OmaSkills Manager
Comment=Native skills, MCP and AI manager for Omarchy
Exec=$BIN/omaskills-manager
Icon=omaskills-manager
Terminal=false
Categories=Development;Utility;
EOT
rm -f "$BIN/omarchy-skill-hub" "$BIN/omarchy-skill-hubctl" "$BIN/omarchy-skill-browser-host" \
 "$DATA/applications/omarchy-skill-hub.desktop" "$DATA/icons/hicolor/scalable/apps/omarchy-skill-hub.svg"
printf 'OmaSkills Manager installed: %s\nLegacy data preserved, not deleted.\n' "$DEST"
