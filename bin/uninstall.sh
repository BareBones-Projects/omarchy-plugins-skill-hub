#!/usr/bin/env bash
# © 2026 BareBones Projects®. All rights reserved.
set -euo pipefail
CFG="${XDG_CONFIG_HOME:-$HOME/.config}"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
BIN="$HOME/.local/bin"
rm -f "$BIN/omaskills-manager" "$BIN/omaskills-managerctl" "$BIN/omaskills-browser-host" \
 "$DATA/applications/omaskills-manager.desktop" "$DATA/icons/hicolor/scalable/apps/omaskills-manager.svg"
rm -rf "$DATA/omaskills-manager/runtime"
for browser in chromium google-chrome BraveSoftware/Brave-Browser; do
 rm -f "$CFG/$browser/NativeMessagingHosts/com.barebones.omaskills.json"
done
printf 'OmaSkills Manager runtime removed. Data and agent skills preserved.\n'
printf 'Remove widget separately: omarchy plugin remove barebones.omaskills-manager\n'
