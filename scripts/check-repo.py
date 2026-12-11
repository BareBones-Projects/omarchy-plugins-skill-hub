# BareBones Projects | CULTURE BY CONCEPT
# Designed by: Justin Levesque-Welsch
# SPDX-FileCopyrightText: 2026 BareBones Projects
# SPDX-License-Identifier: MIT
"""Check distributable source syntax and BareBones attribution without dependencies."""
import ast
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
EXCLUDE = {'.git', 'dist', '__pycache__', '.pytest_cache', '.venv', 'node_modules'}


def main():
    checked = 0
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file() or EXCLUDE.intersection(path.relative_to(ROOT).parts):
            continue
        if path.suffix in {'.pyc', '.pyo'}:
            continue
        text = path.read_text(encoding='utf-8')
        notice = path.with_name(path.name + '.license') if path.suffix == '.json' else path
        attribution = notice.read_text(encoding='utf-8')
        if path.name == 'LICENSE':
            assert 'Copyright (c) 2026 BareBones Projects' in text
        else:
            assert 'SPDX-FileCopyrightText: 2026 BareBones Projects' in attribution, path
            assert 'SPDX-License-Identifier: MIT' in attribution, path
            assert 'Designed by: Justin Levesque-Welsch' in attribution, path
        if path.suffix == '.json':
            json.loads(text)
        elif path.suffix == '.py':
            ast.parse(text, filename=str(path))
        elif path.suffix == '.sh' or path.parent.name == 'bin':
            subprocess.run(['bash', '-n', str(path)], check=True)
        elif path.suffix == '.js':
            subprocess.run(['node', '--check', str(path)], check=True)
        checked += 1
    print(f'Checked attribution and applicable syntax for {checked} files.')


if __name__ == '__main__':
    main()
