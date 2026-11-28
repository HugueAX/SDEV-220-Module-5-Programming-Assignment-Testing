import unittest
from my_sum import sum
from fractions import Fraction

class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fraction(self):
        """
        Test that it can sum a list of fractions
        """
        data = [Fraction(1,4), Fraction(1,4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)

if __name__ == "__main__":
    unittest.main()

# The results of test_list_int() method successfully passed as expected 
# becuase the result was equal to 6.
# The results of the test_list_fraction() method successfully failed as expected
# because the result was 9/10 and not 1
# The result for the failed test (9/10) is the correct sum of 1/4, 1/4, and 2/5