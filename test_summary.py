import unittest
from summary import summarize

class T(unittest.TestCase):
    def test_numeric_only(self):
        s = summarize([{"n": "a", "v": "1"}, {"n": "b", "v": "3"}])
        self.assertNotIn("n", s)
        self.assertEqual(s["v"]["mean"], 2)
        self.assertEqual(s["v"]["max"], 3)
if __name__ == "__main__": unittest.main()
