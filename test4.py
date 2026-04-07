import unittest

def add(a, b):
    return a+b

class TestAdd(unittest.TestCase):
    def test_validInputs(self):
        self.assertEqual(add(2,5), 7)
    def test_invalidInputs(self):
        with self.assertRaises(TypeError):
            add(3,"6")
        with self.assertRaises(TypeError):
            add(None,3)

unittest.main()