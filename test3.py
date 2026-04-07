import unittest

def divide(a, b):
    return a/b

class TestZeroDivision(unittest.TestCase):

    def test_divideByZero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(2,0)

unittest.main()
