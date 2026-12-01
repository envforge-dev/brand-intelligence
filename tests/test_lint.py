import unittest
from scripts.lint_names import lint, normalize

class LintTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize('Ａfter-Hello'), 'afterhello')
    def test_duplicates(self):
        self.assertEqual(lint(['After Hello', 'afterhello'])[0]['kind'], 'duplicate')
    def test_similarity(self):
        self.assertEqual(lint(['Commonhour', 'Commonhours'])[0]['kind'], 'similar-spelling')
    def test_distinct(self):
        self.assertEqual(lint(['Pebble', 'Sunday']), [])
    def test_invalid(self):
        for value in ['name', ['---'], [42]]:
            with self.assertRaises(ValueError):
                lint(value)
