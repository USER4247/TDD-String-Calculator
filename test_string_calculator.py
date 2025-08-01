import unittest
from string_calculator import add

class TestStringCalculator(unittest.TestCase):
    def test_empty_string_returns_zero(self):
        self.assertEqual(add(""), 0)
    
    def test_single_number_returns_itself(self):
        self.assertEqual(add("5"), 5)
        self.assertEqual(add("42"), 42)
