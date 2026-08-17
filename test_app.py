import unittest
from app import Matcher

class ThreeWayTests(unittest.TestCase):
    def test_three_way_match_and_discrepancy(self):
        m=Matcher()
        self.assertTrue(m.add_order('po1',10,5.0))
        self.assertTrue(m.receive('po1',10))
        self.assertTrue(m.invoice('po1',10,50))
        self.assertEqual(m.match('po1').status,'MATCHED')
        self.assertTrue(m.invoice('po1',1,5))
        self.assertEqual(m.match('po1').status,'DISCREPANCY')

    def test_duplicate_and_invalid_records(self):
        m=Matcher()
        self.assertTrue(m.add_order('po1',1,2))
        self.assertFalse(m.add_order('po1',1,2))
        self.assertFalse(m.receive('missing',1))
        self.assertFalse(m.invoice('po1',-1,2))

if __name__ == '__main__':
    unittest.main()
