import unittest

def add(a,b):
    return a+b

def sub(a,b):
    return a-b


class TestFunction(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(3,5), 8)
        self.assertEqual(add(33,5), 38)
        self.assertEqual(add(33,55), 88)
        self.assertEqual(add(7,1), 8)

    def test_sub(self):
        self.assertEqual(sub(5,3), 2)
        self.assertNotEqual(sub(5,3), 5)
        self.assertTrue(5>2)
        self.assertTrue(5<23)
        self.assertFalse(5<3)
        self.assertTrue(sub(4,3)<6)
        self.assertTrue(4%2==0)
if __name__=="__main__":
    unittest.main()
