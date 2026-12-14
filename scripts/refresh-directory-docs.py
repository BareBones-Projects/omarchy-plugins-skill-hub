#!/usr/bin/env python3
"""Refresh per-folder project authoring notes.
© 2026 BareBones Projects. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
"""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
FOOTER="© 2026 BareBones Projects. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners."
EXCLUDED={'dist','.git','__pycache__','.pytest_cache','.venv'}
def source_files():
 return sorted(p for p in ROOT.rglob('*') if p.is_file() and not(set(p.relative_to(ROOT).parts)&EXCLUDED))
def describe(file):
 if file.name=='SKILL.md':return 'Agent instructions, review before importing.'
 if file.suffix=='.py':return 'Python source or tests; add regression tests and verify changes.'
 if file.suffix=='.qml':return 'Native Quickshell component; test on an actual Omarchy desktop.'
 if file.suffix=='.js':return 'Browser extension code; audit permissions and capture trust boundaries.'
 if file.suffix=='.json':return 'Manifest or registry; validate JSON and preserve schema.'
 if file.suffix=='.md':return 'Documentation; update when changing implementation.'
 if file.suffix=='.png':return 'Title illustration; maintain attribution and README reference.'
 if file.suffix=='.svg':return 'Vector asset; preserve geometry and title.'
 return 'Project asset or launcher; validate syntax, usage, ownership and permissions.'
def docs():
 folders=[ROOT]+sorted(p for p in ROOT.rglob('*') if p.is_dir() and not(set(p.relative_to(ROOT).parts)&EXCLUDED))
 out={}
 for folder in folders:
  name='root' if folder==ROOT else folder.name
  target=folder/('alt-productions-'+name+'.md')
  lines=['# // '+str(folder.relative_to(ROOT)),'','**Purpose:** Project resources, source and documentation for this directory.','','## File usage and editing','']
  for file in sorted(p for p in folder.iterdir() if p.is_file() and p!=target):
   lines.append('- `'+file.name+'`: '+describe(file))
  lines+=['','## Maintenance','','Review changes, tests and release history for every pull request.','',''+FOOTER,'']
  out[target]='\n'.join(lines)
 listing=set(source_files())|set(out)
 listing.add(ROOT/'folder-structure.txt')
 out[ROOT/'folder-structure.txt']='OMASKILLS MANAGER v0.7.0 / folder structure\n'+FOOTER+'\n\n'+'\n'.join(str(p.relative_to(ROOT)) for p in sorted(listing))+'\n'
 return out
def main(check=False):
 expected=docs()
 stale=[p for p,content in expected.items() if not p.is_file() or p.read_text()!=content]
 if check:
  for p in stale:print('OUTDATED',p.relative_to(ROOT))
  return int(bool(stale))
 for p,content in expected.items():p.write_text(content)
 return 0
if __name__=='__main__':sys.exit(main('--check' in sys.argv))
