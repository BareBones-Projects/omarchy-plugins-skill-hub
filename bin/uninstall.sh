#!/usr/bin/env bash
# BareBones Projects | CULTURE BY CONCEPT
# Designed by: Justin Levesque-Welsch
# SPDX-FileCopyrightText: 2026 BareBones Projects
# SPDX-License-Identifier: MIT
# BareBones Projects, Designed by: Justin Levesque-Welsch
set -euo pipefail
HOME_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}"
HOME_DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
if command -v systemctl >/dev/null; then
  systemctl --user disable --now omarchy-skill-hub.service >/dev/null 2>&1 || true
fi
rm -f "$HOME_CONFIG/systemd/user/omarchy-skill-hub.service" \
  "$HOME_DATA/applications/omarchy-skill-hub.desktop" \
  "$HOME/.local/bin/omarchy-skill-hub" \
  "$HOME/.local/bin/omarchy-skill-hubctl" \
  "$HOME_DATA/icons/hicolor/scalable/apps/omarchy-skill-hub.svg"
rm -rf "$HOME_DATA/omarchy-skill-hub/runtime"
if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload >/dev/null 2>&1 || true
fi
printf 'Backend service and launcher removed. Data, keys and agent skills retained.\n'
printf 'To remove the separate Omarchy widget: omarchy plugin remove barebones.skill-hub\n'
