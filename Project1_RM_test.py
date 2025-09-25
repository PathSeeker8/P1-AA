#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
File: Project1_RM_test.py
Author: Rafael Martinez

Description: Unit tests for Project1_RM.py. 
    These test cases check to make sure that my root_multiply_algo function works correctly:
    - edge cases
    - small arrays
    - int handling
    - larger arrays
    - stress test with n @ 5000
    
Directions: Ensure that the main script is in the same dir. so the import below works. That is all.
"""

import unittest
from Project1_RM import root_multiply_algo

# Here we are storing all our test cases in one class.
class RootMultiplyAlgoP1Test(unittest.TestCase):

    def test_edge_case(self):
        """
        TC: N <= 5 should return None (values too small to work)

        Array values are initialized for this test and the result is stored from a run of the function.
        "self.assertIsNone(result)" is ensuring that we want to receive "None" for it to pass.
        """
        
        a = [1.0] * 5
        b = [1.0] * 5
        result = root_multiply_algo(a, b, 5)
        self.assertIsNone(result)

    def test_small_array(self):
        """
        TC: Small arrays that are the same values (n >= 12) should give you a legal float sum
        
        Array values are initialized for this test and the result is stored from a run of the function.
        "n" here HAS to be at least 11 for this test to work.
        "self.assert..." is ensuring that we want the result to be both a float and it's more than 0 for it to pass.
        """
        
        n = 14
        a = [1.0] * n
        b = [1.0] * n
        result = root_multiply_algo(a, b, n)
        self.assertIsInstance(result, float)
        self.assertGreater(result, 0.0)

    def test_ints(self): 
        """
        TC: Any arrays with int values should be handled correctly and process without an error.
        
        Array values are initialized as 0s in a and 1s in b for this test and the result is stored from a run of the function.
        Can use any int really, "self.assert..." is ensuring that we want the result to be equal to 0.0.
        """
        n = 31
        a = [0] * n 
        b = [1] * n 
        result = root_multiply_algo(a, b, n)
        self.assertEqual(result, 0.0)

    def test_large_array(self):
        """
        TC: Larger arrays that have the same values should still return an answer fast
        
        Array values are initialized for this test and the result is stored from a run of the function.
        "n" here is set to 200 so it checks if it also doesn't crash for a large array and responds well.
        "self.assert..." is ensuring that we want the result to be both a float and it's more than 0 for it to pass.
        """
        
        n = 231
        a = [1.0] * n
        b = [1.0] * n
        result = root_multiply_algo(a, b, n)
        self.assertIsInstance(result, float)
        self.assertGreater(result, 0.0)

    def test_stress(self):
        """
        TC: Stress test the algo with n=5000 to confirm it can actually run w/out crashing.
        
        Array values are initialized for this test and the result is stored from a run of the function.
        "n" here HAS to be a very high number (more than the last one) for this test to work.
        "self.assert..." is ensuring that we want the result to be both a float and it's more than 0 for it to pass.
        """
        
        n = 5000
        a = [1.0] * n
        b = [1.0] * n
        result = root_multiply_algo(a, b, n)
        self.assertIsInstance(result, float)
        self.assertGreater(result, 0.0)

if __name__ == "__main__":
    unittest.main()