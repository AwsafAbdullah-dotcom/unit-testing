import unittest 

def search():
    rr = ["apple", "mango", "orange"]
    return rr

class TestIn(unittest.TestCase):

    def test_inside(self):
        self.assertIn("orange",search())
        self.assertIn("apple",search())

unittest.main()