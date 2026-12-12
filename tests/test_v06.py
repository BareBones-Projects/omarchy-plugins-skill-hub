import json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class V06(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.h=Path(self.t.name);self.env=os.environ.copy();self.env.update(HOME=str(self.h),XDG_CONFIG_HOME=str(self.h/'config'),XDG_DATA_HOME=str(self.h/'data'),PYTHONPATH=str(ROOT))
 def cli(self,*args):return subprocess.run([sys.executable,'-m','app.native_cli',*args],cwd=ROOT,env=self.env,text=True,capture_output=True)
 def test_migration_idempotent(self):
  import sqlite3
  d=self.h/'data/omarchy-skill-hub';d.mkdir(parents=True)
  with sqlite3.connect(d/'skills.sqlite3') as db:db.execute('CREATE TABLE test (a TEXT)')
  c=self.h/'config/omarchy-skill-hub';c.mkdir(parents=True)
  (c/'provider.env').write_text('SAVED=1\n')
  for _ in range(2):
   r=subprocess.run([sys.executable,'-m','app.migration'],cwd=ROOT,env=self.env,text=True,capture_output=True)
   self.assertEqual(r.returncode,0,r.stderr)
  self.assertTrue((self.h/'data/omaskills-manager/skills.sqlite3').exists())
  self.assertEqual((self.h/'config/omaskills-manager/provider.env').stat().st_mode&0o777,0o600)
 def test_portable_markdown(self):
  r=self.cli('create','Archive Builder','Use when archiving.','All');self.assertEqual(r.returncode,0,r.stderr)
  sid=json.loads(r.stdout)['id']
  self.assertTrue(json.loads(self.cli('skill-validate',sid).stdout)['valid'])
  self.assertIn('markdown',json.loads(self.cli('skill-export',sid).stdout))
  good='---\nname: new-skill\ndescription: "test"\n---\n\n# Steps'
  self.assertEqual(self.cli('skill-import',good,'All').returncode,0)
  self.assertNotEqual(self.cli('skill-import','---\nname: ../../bad\ndescription: a\n---\nbody','All').returncode,0)
 def test_identity(self):
  m=json.loads((ROOT/'manifest.json').read_text());self.assertEqual(m['id'],'barebones.omaskills-manager')
  self.assertTrue((ROOT/'bin/omaskills-managerctl').exists())
