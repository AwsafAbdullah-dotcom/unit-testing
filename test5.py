import unittest 

def getName():
    return "Awsaf"

class TestIsInstance(unittest.TestCase):
    def test_type(self):
        self.assertIsInstance(getName(), str)
        self.assertIsInstance(235, int)
        self.assertIsInstance(235.5, float)
        self.assertIsInstance([2,3,5],list)

unittest.main()