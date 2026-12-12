import json, os, struct, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class UpgradeTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.home=Path(self.tmp.name);self.env=os.environ.copy();self.env.update(HOME=str(self.home),XDG_CONFIG_HOME=str(self.home/'config'),XDG_DATA_HOME=str(self.home/'data'),PYTHONPATH=str(ROOT))
 def cli(self,*args,input=None):return subprocess.run([sys.executable,'-m','app.native_cli',*args],input=input,env=self.env,text=True,capture_output=True,cwd=ROOT)
 def test_markdown_editor_roundtrip(self):
  r=self.cli('create','Test Markup','First content','All');self.assertEqual(r.returncode,0,r.stderr)
  sid=json.loads(r.stdout)['id'];self.assertEqual(self.cli('skill-save',sid,'---\nname: test-markup\ndescription: Test\n---\n\n# Updated').returncode,0)
  fetched=json.loads(self.cli('skill-get',sid).stdout)
  self.assertIn('# Updated',fetched['skill']['content'])
  self.assertNotEqual(self.cli('skill-save',sid,'').returncode,0)
 def test_folder_diagnosis_and_repair(self):
  info=json.loads(self.cli('paths').stdout);self.assertIn('config',info['paths']);self.assertIn('data',info['paths'])
  repaired=self.cli('folders-repair');self.assertEqual(repaired.returncode,0,repaired.stderr)
  self.assertTrue((self.home/'config/omaskills-manager').is_dir())
  self.assertTrue((self.home/'data/omaskills-manager').is_dir())
 def test_browser_message_capture_and_draft(self):
  msg={'action':'capture','title':'Example Page','url':'https://example.org/page','text':'A sample process with steps'}
  encoded=json.dumps(msg).encode();data=struct.pack('<I',len(encoded))+encoded
  r=subprocess.run([sys.executable,'-m','app.browser_host'],input=data,env=self.env,capture_output=True,cwd=ROOT)
  self.assertEqual(r.returncode,0,r.stderr.decode())
  length=struct.unpack('<I',r.stdout[:4])[0];reply=json.loads(r.stdout[4:4+length]);self.assertTrue(reply['ok'])
  drafts=json.loads(self.cli('drafts').stdout)['drafts'];self.assertEqual(len(drafts),1)
  self.assertEqual(json.loads(self.cli('draft-get',drafts[0]['id']).stdout)['draft']['title'],'Example Page')
 def test_browser_rejects_unsafe_url_and_large_text(self):
  from app.browser_host import validate_capture
  with self.assertRaises(ValueError):validate_capture({'title':'bad','url':'file:///etc/passwd','text':'abc'})
  with self.assertRaises(ValueError):validate_capture({'title':'bad','url':'https://example.org','text':'x'*60000})
 def test_native_layout_and_capture_ui(self):
  s=(ROOT/'Panel.qml').read_text();self.assertIn('id: tabs',s);self.assertIn('(tabs.width - 3 * tabs.spacing) / 4',s)
  self.assertIn('MARKDOWN',s);self.assertIn('CAPTURED PAGES',s);self.assertIn('FOLDER STATUS',s)
  bg=(ROOT/'extension/background.js').read_text();self.assertIn('sendNativeMessage',bg);self.assertNotIn('127.0.0.1:8765',bg)
 def test_browser_install_requires_extension_id(self):
  self.assertTrue((ROOT/'bin/register-browser.sh').exists())
  r=subprocess.run(['bash',str(ROOT/'bin/register-browser.sh'),'invalid'],env=self.env,capture_output=True,text=True)
  self.assertNotEqual(r.returncode,0)
if __name__=='__main__':unittest.main()
