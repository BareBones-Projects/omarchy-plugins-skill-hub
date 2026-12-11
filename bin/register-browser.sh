#!/usr/bin/env bash
# Explicit registration for a user-approved unpacked Chromium extension.
set -euo pipefail
EXT_ID="${1:-}"
if [[ ! "$EXT_ID" =~ ^[a-p]{32}$ ]]; then
  echo 'Usage: bash bin/register-browser.sh <32-letter Chrome extension ID>' >&2
  exit 2
fi
CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}"
HOST="$HOME/.local/bin/omarchy-skill-browser-host"
if [[ ! -x "$HOST" ]]; then echo 'Install Skill Hub first' >&2; exit 2; fi
for browser in chromium google-chrome BraveSoftware/Brave-Browser; do
  DIR="$CONFIG/$browser/NativeMessagingHosts"
  mkdir -p "$DIR"
  python - "$DIR/com.barebones.skillhub.json" "$HOST" "$EXT_ID" <<'PYHOST'
import json,sys
from pathlib import Path
path,host,extension_id=sys.argv[1:]
Path(path).write_text(json.dumps({'name':'com.barebones.skillhub','description':'Capture a reviewed webpage as a Skill Hub draft','path':host,'type':'stdio','allowed_origins':['chrome-extension://'+extension_id+'/']},indent=2)+'\n')
PYHOST
done
echo 'Browser integration registered for explicit capture. Reload the extension.'
