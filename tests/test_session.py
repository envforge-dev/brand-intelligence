import unittest
from scripts.session import review

class SessionTests(unittest.TestCase):
    def test_rejected(self):
        session = {'feedback': [{'name':'Common Hour','decision':'dislike'}]}
        result = review(session, ['commonhour','Commonhours','Pebble'])
        self.assertEqual(result[0]['rejected_similarity'], ['Common Hour'])
        self.assertTrue(result[1]['rejected_similarity'])
        self.assertFalse(result[2]['rejected_similarity'])
    def test_liked(self):
        self.assertEqual(review({'feedback':[{'name':'Pebble','decision':'like'}]}, ['Pebble'])[0]['rejected_similarity'], [])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            review({'feedback':[{'name':'A','decision':'maybe'}]}, ['B'])
    def test_unicode(self):
        self.assertTrue(review({'feedback':[{'name':'ＡＢＣＤ','decision':'dislike'}]}, ['abcd'])[0]['rejected_similarity'])
