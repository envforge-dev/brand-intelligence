import unittest
from scripts.evaluate import evaluate, WEIGHTS

class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.c={'name':'Example','ratings':dict.fromkeys(WEIGHTS,4)}
    def test_perfect_not_clear(self):
        r=evaluate(self.c)
        self.assertEqual(r['score'],100)
        self.assertEqual(r['legal_status'],'NOT_CLEARED')
    def test_hard_gate(self):
        self.c['hard_failures']=['Misleading']
        self.assertEqual(evaluate(self.c)['decision'],'EXCLUDE')
    def test_unknown(self):
        self.c['ratings']['fit']=None
        self.assertIsNone(evaluate(self.c)['score'])
    def test_invalid(self):
        self.c['ratings']['fit']=True
        with self.assertRaises(ValueError): evaluate(self.c)
    def test_missing_evidence(self):
        self.c['evidence']=[{'status':'NO_MATCH_FOUND'}]
        with self.assertRaises(ValueError): evaluate(self.c)
    def test_conflict(self):
        self.c['evidence']=[dict(status='CONFLICT_FOUND',type='example',query='example',market='example',source='https://example.com',date='2026-01-01',observation='Synthetic conflict',limitations='Fixture only')]
        self.assertEqual(evaluate(self.c)['decision'],'EXCLUDE')
