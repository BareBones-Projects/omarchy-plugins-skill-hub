#!/usr/bin/env bash
# BareBones Projects | CULTURE BY CONCEPT
# Designed by: Justin Levesque-Welsch
# SPDX-FileCopyrightText: 2026 BareBones Projects
# SPDX-License-Identifier: MIT
# © 2026 BareBones Projects®. All rights reserved.
set -u
PLUGIN_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy/plugins/barebones.skill-hub"
RUNTIME="${XDG_DATA_HOME:-$HOME/.local/share}/omarchy-skill-hub/runtime"
printf '\n// OMARCHY SKILL HUB DIAGNOSTICS\n'
for name in omarchy omarchy-shell python qmllint; do
  if command -v "$name" >/dev/null 2>&1; then printf '[OK] %s\n' "$name"; else printf '[MISSING] %s\n' "$name"; fi
done
if [[ -f "$RUNTIME/app/native_cli.py" ]]; then
  printf '[OK] Python bridge installed\n'
  if [[ -x "$HOME/.local/bin/omarchy-skill-hubctl" ]]; then "$HOME/.local/bin/omarchy-skill-hubctl" status || true; fi
else
  printf '[MISSING] runtime: run bash %s/bin/install.sh\n' "$PLUGIN_DIR"
fi
if [[ -d "$PLUGIN_DIR" ]]; then
  if command -v omarchy >/dev/null 2>&1; then omarchy plugin validate "$PLUGIN_DIR" || true; fi
  if command -v qmllint >/dev/null 2>&1 && [[ -d "${OMARCHY_PATH:-/usr/share/omarchy}/shell" ]]; then
    qmllint -I "${OMARCHY_PATH:-/usr/share/omarchy}/shell" "$PLUGIN_DIR/BarWidget.qml" "$PLUGIN_DIR/Panel.qml" || true
  fi
else printf '[MISSING] Omarchy plugin at %s\n' "$PLUGIN_DIR"; fi
printf 'Live popup check: omarchy-shell shell summon barebones.skill-hub '\''{}'\''\n'
printf 'Logs: qs log -p "$OMARCHY_PATH/shell" --tail 100\n'
