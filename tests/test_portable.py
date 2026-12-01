import unittest
from pathlib import Path
import portable_engine as portable
from scripts import naming_engine, creative_engine
from tools.build_portable import build
from test_naming_engine import BRIEF, BATCH, reviews

class PortableTests(unittest.TestCase):
    def test_generated_files_current(self):
        root = Path(__file__).resolve().parents[1]
        for name, content in build(root).items():
            self.assertEqual((root / name).read_bytes(), content.encode('utf-8'), name)

    def test_generation_parity(self):
        self.assertEqual(portable.prepare(BRIEF), naming_engine.prepare(BRIEF))

    def test_selection_parity(self):
        state = portable.pool(BRIEF, [BATCH])
        self.assertEqual(state, naming_engine.pool(BRIEF, [BATCH]))
        self.assertEqual(portable.select(state, reviews(state)), naming_engine.select(state, reviews(state)))

    def test_discovery_parity(self):
        brief = {'idea': 'travel and learning'}
        self.assertEqual(portable.seeds(brief), creative_engine.seeds(brief))
