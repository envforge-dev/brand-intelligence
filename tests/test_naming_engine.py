import unittest
from scripts.naming_engine import prepare, pool, review_request, select, run, DIMENSIONS

BRIEF = {'idea': 'Synthetic neighborhood events', 'rejected': ['Common Hour']}
BATCH = {'candidates': [dict(name=n, territory=t, concept='Fixture only') for n,t in [('Commonhours','a'),('Pebble','b'),('Peb-ble','c'),('Turnstile','b'),('Paper Kite','d')]]}


def reviews(state):
    return {'reviews': [dict(id=c['id'], **dict.fromkeys(DIMENSIONS, 4), **{'pass': True}, objection='Fixture concern') for c in state['candidates']]}


class EngineTests(unittest.TestCase):
    def test_two_directions(self):
        self.assertEqual(len(prepare(BRIEF)), 2)
        self.assertNotEqual(prepare(BRIEF)[0]['instruction'], prepare(BRIEF)[1]['instruction'])
    def test_rejected_and_duplicate(self):
        state = pool(BRIEF, [BATCH])
        self.assertEqual(len(state['dropped']), 2)
        self.assertEqual(len(state['candidates']), 3)
    def test_blind_review(self):
        state = pool(BRIEF, [BATCH])
        self.assertNotIn('concept', review_request(state)['candidates'][0])
    def test_diversity(self):
        state = pool(BRIEF, [BATCH])
        result = select(state, reviews(state))
        self.assertEqual(len(result['shortlist']), 2)
        self.assertEqual(result['legal_status'], 'NOT_CLEARED')
        self.assertFalse(result['quality_validated'])
    def test_fail_gate(self):
        state = pool(BRIEF, [BATCH])
        review = reviews(state)
        for item in review['reviews']:
            item['naturalness'] = 2
        self.assertEqual(select(state, review)['shortlist'], [])
    def test_missing_review(self):
        with self.assertRaises(ValueError):
            select(pool(BRIEF, [BATCH]), {'reviews': []})
    def test_orchestration(self):
        stages = []
        def model(req):
            stages.append(req['stage'])
            return BATCH if req['stage'] == 'generate' else reviews({'candidates': req['candidates']})
        result = run(BRIEF, model)
        self.assertEqual(stages, ['generate','generate','review'])
        self.assertEqual(len(result['shortlist']), 2)
