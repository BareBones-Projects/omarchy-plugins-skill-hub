#!/usr/bin/env bash
# © 2026 BareBones Projects®. All rights reserved.
set -u
PLUGIN_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/plugins/barebones.omaskills-manager"
RUNTIME="${XDG_DATA_HOME:-$HOME/.local/share}/omaskills-manager/runtime"
printf '\n// OMASKILLS MANAGER DIAGNOSTICS\n'
for command_name in omarchy omarchy-shell python qmllint; do
  if command -v "$command_name" >/dev/null 2>&1; then printf '[OK] %s\n' "$command_name"; else printf '[MISSING] %s\n' "$command_name"; fi
done
if [[ -f "$RUNTIME/app/native_cli.py" ]]; then
  printf '[OK] Python bridge installed\n'
  if [[ -x "$HOME/.local/bin/omaskills-managerctl" ]]; then "$HOME/.local/bin/omaskills-managerctl" status || true; fi
else
  printf '[MISSING] runtime: run bash %s/bin/install.sh\n' "$PLUGIN_DIR"
fi
if [[ -d "$PLUGIN_DIR" ]]; then
  if command -v omarchy >/dev/null 2>&1; then omarchy plugin validate "$PLUGIN_DIR" || true; fi
  if command -v qmllint >/dev/null 2>&1 && [[ -d "${OMARCHY_PATH:-/usr/share/omarchy}/shell" ]]; then
    qmllint -I "${OMARCHY_PATH:-/usr/share/omarchy}/shell" "$PLUGIN_DIR/BarWidget.qml" "$PLUGIN_DIR/Panel.qml" || true
  fi
else printf '[MISSING] Omarchy plugin at %s\n' "$PLUGIN_DIR"; fi
printf 'Live popup check: omarchy-shell shell summon barebones.omaskills-manager '\''{}'\''\n'
printf 'Logs: qs log -p "${OMARCHY_PATH:-/usr/share/omarchy}/shell" --tail 100\n'
