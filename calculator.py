import unittest

def add(a, b):
    return a+b

def sub(a, b):
    return a-b

def mul(a, b):
    return a*b

def div(a, b):
    return a/b

class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(3,4), 7)
        self.assertEqual(add(-1,-1), -2)

    def test_sub(self):
        with self.assertRaises(TypeError):
            sub("4", 3)
    def test_mul(self):
        self.assertEqual(mul(3,-6), -18)

    def test_div(self):
        with self.assertRaises(ZeroDivisionError):
            div(4,0)

unittest.main()
