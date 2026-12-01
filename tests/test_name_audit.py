import unittest
from scripts.name_audit import audit


class NameAuditTests(unittest.TestCase):
    def codes(self, *args, **kwargs):
        return {w['code'] for w in audit(*args, **kwargs)['warnings']}

    def test_common_expression(self):
        for name in ('CountMeIn', 'count me in', 'ＣｏｕｎｔＭｅＩｎ'):
            self.assertIn('COMMON_EXPRESSION', self.codes(name))

    def test_rejected_variant(self):
        self.assertIn('REJECTED_SIMILARITY', self.codes('Commonhours', ['Common Hour']))

    def test_template(self):
        self.assertIn('LITERAL_TEMPLATE', self.codes('BookMyEvent', category_words=['event']))

    def test_long_phrase(self):
        self.assertIn('LONG_PHRASE', self.codes('A Walk Through Town'))

    def test_no_false_clearance(self):
        result = audit('Pebble')
        self.assertEqual(result['legal_status'], 'NOT_CLEARED')
        self.assertFalse(result['quality_validated'])
        self.assertEqual(result['warnings'], [])

    def test_invalid(self):
        for args in [(None,), ('---',), ('Name', 'wrong'), ('Name', [42]), ('Name', [], [None])]:
            with self.assertRaises(ValueError):
                audit(*args)

    def test_non_latin(self):
        self.assertEqual(audit('ಕನ್ನಡ')['name'], 'ಕನ್ನಡ')
