"""Curated original skills. Import never syncs to external agents.
© 2026 BareBones Projects. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
"""
import json
import re
from pathlib import Path
from .portability import parse_markdown
from . import core
SLUG=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
def list_entries(root):
    root=Path(root)
    entries=json.loads((root/'registry.json').read_text(encoding='utf-8'))['skills']
    result=[]
    for entry in entries:
        slug=entry['slug']
        if not SLUG.fullmatch(slug):raise ValueError('Invalid catalog slug')
        path=Path(entry['path'])
        if path.is_absolute() or path.parts!=('skills',slug,'SKILL.md'):raise ValueError('Invalid skill path')
        file=root/path
        if file.is_symlink() or not file.is_file():raise ValueError('Unsafe or missing skill file')
        if parse_markdown(file.read_text(encoding='utf-8'))['name']!=slug:raise ValueError('Skill slug mismatch')
        result.append(dict(entry))
    return result
def import_entry(slug,root,agent='All',path=None):
    if not isinstance(slug,str) or not SLUG.fullmatch(slug):raise ValueError('Invalid skill slug')
    item=next((x for x in list_entries(root) if x['slug']==slug),None)
    if not item:raise KeyError('Unknown catalog skill')
    if agent!='All' and agent not in core.KNOWN_AGENTS:raise ValueError('Unknown agent')
    markdown=(Path(root)/item['path']).read_text(encoding='utf-8')
    options={} if path is None else {'path':path}
    ident=core.create_skill(slug.replace('-',' ').title(),markdown,[agent],**options)
    return {'id':ident,'slug':slug,'status':'imported-local-only'}
