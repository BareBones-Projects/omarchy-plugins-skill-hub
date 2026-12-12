"""Non-destructive migration from Omarchy Skill Hub into OmaSkills Manager."""
import json,os,sqlite3
from pathlib import Path
LEGACY='omarchy-skill-hub'
NEW='omaskills-manager'
def migrate(config_root=None,data_root=None):
 cfg=Path(config_root or os.getenv('XDG_CONFIG_HOME',Path.home()/'.config'))
 data=Path(data_root or os.getenv('XDG_DATA_HOME',Path.home()/'.local/share'))
 old_cfg,new_cfg=cfg/LEGACY,cfg/NEW
 old_data,new_data=data/LEGACY,data/NEW
 outcome={'database':'absent','configuration':[]}
 for old,new in ((old_cfg,new_cfg),(old_data,new_data)):
  if old.is_symlink() or new.is_symlink():raise ValueError('Refusing symlinked application directory')
 if old_data.is_dir() and (old_data/'skills.sqlite3').is_file():
  src=old_data/'skills.sqlite3';dest=new_data/'skills.sqlite3'
  if src.is_symlink() or dest.is_symlink():raise ValueError('Refusing symlinked database')
  if dest.exists():outcome['database']='preserved-new'
  else:
   new_data.mkdir(parents=True,exist_ok=True)
   with sqlite3.connect(f'file:{src}?mode=ro',uri=True) as source,sqlite3.connect(dest) as target:source.backup(target)
   dest.chmod(0o600);outcome['database']='copied'
 for name in ('provider.env','config.json','mcp.json'):
  old=old_cfg/name;new=new_cfg/name
  if old.is_symlink() or new.is_symlink():raise ValueError('Refusing symlinked settings file')
  if old.is_file() and not new.exists():
   new_cfg.mkdir(parents=True,exist_ok=True);new.write_bytes(old.read_bytes());new.chmod(0o600);outcome['configuration'].append(name)
 return outcome
if __name__=='__main__':
 try:print(json.dumps(migrate()))
 except (OSError,ValueError,sqlite3.Error) as e:
  print(json.dumps({'error':str(e)}));raise SystemExit(2)
