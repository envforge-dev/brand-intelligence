import unittest
from scripts.creative_engine import discover, seeds, sound_profile, run_adaptive
from scripts.naming_engine import DIMENSIONS


class CreativeTests(unittest.TestCase):
    def test_discovery(self):
        fields = discover({'idea':'People book events and trips with verified hosts'})
        self.assertIn('gathering', {x['field'] for x in fields})
        self.assertIn('movement', {x['field'] for x in fields})

    def test_unknown(self):
        self.assertEqual(discover({'idea':'xyzzy'}), [])

    def test_seeds(self):
        result = seeds({'idea':'travel and learning'})
        self.assertTrue(result['construction_seeds'])
        self.assertEqual(result['status'], 'RAW_MATERIAL_NOT_RECOMMENDATIONS')

    def test_sound(self):
        self.assertEqual(sound_profile('Paper Kite')['syllables'], 3)
        self.assertIsNone(sound_profile('ಕನ್ನಡ')['syllables'])

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            discover({'idea':'events','concepts':'bad'})
        with self.assertRaises(ValueError):
            run_adaptive({'idea':'events'}, None, max_rounds=4)

    def test_feedback_and_recovery(self):
        stages = []
        def model(req):
            stages.append(req)
            if req['stage'] == 'generate':
                names = ['Common Hour'] if req['round'] == 1 else ['Paper Kite']
                return {'candidates':[dict(name=n,territory='new',concept='fixture') for n in names]}
            return {'reviews':[dict(id=c['id'], **dict.fromkeys(DIMENSIONS, 4), **{'pass':c['name'] != 'Common Hour'}, objection='Fixture critique') for c in req['candidates']]}
        result = run_adaptive({'idea':'events'}, model, target=1)
        self.assertEqual(len(result['rounds']), 2)
        self.assertEqual(result['shortlist'][0]['name'], 'Paper Kite')
        self.assertIn('Common Hour', stages[3]['brief']['rejected'])
        self.assertTrue(stages[3]['feedback'])
        self.assertFalse(result['quality_validated'])

    def test_bounded_failure(self):
        def model(req):
            return {'candidates':[]}
        result = run_adaptive({'idea':'events'}, model, max_rounds=2)
        self.assertEqual(len(result['rounds']), 2)
        self.assertEqual(result['shortlist'], [])
        self.assertFalse(result['target_reached'])
