"""Portable SKILL.md validation, import, and export."""
import re
from . import core
FRONT=re.compile(r'\A---\r?\n(?P<meta>.*?)\r?\n---\r?\n(?P<body>[\s\S]*)\Z',re.S)
SLUG=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
def parse_markdown(markdown):
 if not isinstance(markdown,str) or len(markdown)>200000:raise ValueError('Markdown content exceeds limit')
 match=FRONT.fullmatch(markdown)
 if not match:raise ValueError('SKILL.md requires YAML frontmatter and Markdown body')
 fields={}
 for line in match.group('meta').splitlines():
  if not line.strip() or line.lstrip().startswith('#'):continue
  key,sep,val=line.partition(':')
  if not sep or key.strip() not in ('name','description') or key.strip() in fields:raise ValueError('Invalid SKILL.md frontmatter')
  fields[key.strip()]=val.strip()
 name=fields.get('name','')
 if not SLUG.fullmatch(name) or len(name)>64:raise ValueError('Invalid skill slug')
 description=fields.get('description','').strip('"\' ')
 if not description or len(description)>2000:raise ValueError('Description required')
 if not match.group('body').strip():raise ValueError('Markdown body empty')
 return {'name':name,'description':description,'body':match.group('body')}
def export_skill(skill_id):
 skill=core.get_skill(skill_id);markdown=core.skill_markdown(skill)
 parse_markdown(markdown)
 return {'name':skill['slug'],'title':skill['title'],'markdown':markdown,'agents':skill['agents'],'enabled':bool(skill['enabled'])}
def import_skill(markdown,agent):
 parsed=parse_markdown(markdown)
 if agent!='All' and agent not in core.KNOWN_AGENTS:raise ValueError('Unknown agent')
 sid=core.create_skill(parsed['name'].replace('-',' ').title(),markdown,[agent])
 return {'id':sid,'name':parsed['name']}
