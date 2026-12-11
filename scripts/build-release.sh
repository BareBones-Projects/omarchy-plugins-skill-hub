#!/usr/bin/env bash
# BareBones Projects | CULTURE BY CONCEPT
# Designed by: Justin Levesque-Welsch
# SPDX-FileCopyrightText: 2026 BareBones Projects
# SPDX-License-Identifier: MIT
# © 2026 BareBones Projects®. All rights reserved.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$SRC"
python "$SRC/scripts/check-repo.py"
VERSION="$(python -c 'import json,sys;print(json.load(open(sys.argv[1]))["version"])' "$SRC/manifest.json")"
OUT="${1:-$SRC/dist}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
python -m unittest discover -s "$SRC/tests" -v
python -m compileall -q "$SRC/app"
for script in "$SRC"/bin/* "$SRC"/scripts/*.sh; do bash -n "$script"; done
python -m json.tool "$SRC/manifest.json" >/dev/null
python - "$SRC" "$OUT" "$VERSION" <<'PY'
import sys,zipfile,hashlib
from pathlib import Path
src,out,version=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
files=[p for p in src.rglob('*') if p.is_file() and not p.is_relative_to(out) and not any(x in p.parts for x in ('dist','.git','__pycache__','.pytest_cache','.venv','node_modules')) and p.suffix not in ('.pyc','.pyo')]
archive=out/f'omarchy-skill-hub-v{version}.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in sorted(files):
  info=zipfile.ZipInfo('omarchy-skill-hub/'+p.relative_to(src).as_posix(),date_time=(2026,1,1,0,0,0))
  info.external_attr=((0o755 if p.parent.name in ('bin','scripts') else 0o644) << 16)
  info.compress_type=zipfile.ZIP_DEFLATED
  z.writestr(info,p.read_bytes())
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 assert 'omarchy-skill-hub/manifest.json' in z.namelist()
sha=hashlib.sha256(archive.read_bytes()).hexdigest()
(out/(archive.name+'.sha256')).write_text(f'{sha}  {archive.name}\n')
print(f'Built {archive} SHA256 {sha}')
PY
