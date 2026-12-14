"""Phase 3 curated skills and documentation contract."""
import unittest
from pathlib import Path
from app import skill_catalog
from app.portability import parse_markdown
ROOT=Path(__file__).resolve().parents[1]
class Phase3(unittest.TestCase):
 def test_catalog_covers_all_categories(self):
  expected={'security-coding','sql','server-security','game-development','figma','master-coder','alt','barebones','justinbones','unreal-engine','api','obsidian'}
  entries=skill_catalog.list_entries(ROOT/'catalog')
  self.assertTrue(expected <= {e['category'] for e in entries})
  for entry in entries:self.assertEqual(parse_markdown((ROOT/'catalog'/entry['path']).read_text())['name'],entry['slug'])
 def test_import_only_creates_local_record(self):
  import tempfile
  from app import core
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'skills.sqlite3'
   result=skill_catalog.import_entry('secure-code-review',ROOT/'catalog',path=p)
   self.assertEqual(result['status'],'imported-local-only')
   self.assertEqual(core.list_skills(path=p)[0]['slug'],'secure-code-review')
 def test_invalid_slug_is_not_a_file_path(self):
  with self.assertRaises(ValueError):skill_catalog.import_entry('../../etc/passwd',ROOT/'catalog')
