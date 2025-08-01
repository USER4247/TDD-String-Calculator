import unittest
from string_calculator import add

class TestStringCalculator(unittest.TestCase):
    def test_empty_string_returns_zero(self):
        self.assertEqual(add(""), 0)
    
    def test_single_number_returns_itself(self):
        self.assertEqual(add("5"), 5)
        self.assertEqual(add("42"), 42)
    
    def test_two_comma_separated_numbers(self):
        self.assertEqual(add("1,2"), 3)
        self.assertEqual(add("10,5"), 15)
    
    def test_multiple_comma_separated_numbers(self):
        self.assertEqual(add("1,2,3"), 6)
        self.assertEqual(add("5,10,20,15"), 50)
    
    def test_newline_and_comma_delimiters(self):
        self.assertEqual(add("1\n2,3"), 6)
        self.assertEqual(add("4\n5\n6,7"), 22)
    
    def test_multiple_numbers_with_comma_and_newline(self):
        self.assertEqual(add("1,2,3,4"), 10)
        self.assertEqual(add("5\n5\n5\n5"), 20)
        self.assertEqual(add("1\n2,3\n4,5"), 15)

    def test_custom_delimiter(self):
        self.assertEqual(add("//;\n1;2"), 3)
        self.assertEqual(add("//|\n4|5|6"), 15)
    
    def test_negative_numbers_raise_exception(self):
        with self.assertRaises(ValueError) as context:
            add("1,-2,3,-4")
        self.assertEqual(str(context.exception), "Negatives not allowed: -2,-4")

    def test_multichar_custom_delimiter(self):
        self.assertEqual(add("//[***]\n1***2***3"), 6)

    def test_multiple_custom_delimiters(self):
        self.assertEqual(add("//[*][%]\n1*2%3"), 6)

    def test_multiple_multi_char_custom_delimiters(self):
        self.assertEqual(add("//[***][%%]\n1***2%%3"), 6)

    def test_ignore_numbers_greater_than_1000(self):
        self.assertEqual(add("2,1001"), 2)