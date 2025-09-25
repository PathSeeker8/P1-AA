#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
File: Project1_RM.py
Author: Rafael Martinez

Description: Computes a nested sum, sum += a[j] * b[k]. The outer loop starts at 5 and grows multiplicatively by sqrt(3), stopping when j >= n/2. The inner loop starts at 5 and grows multiplicatively by sqrt(2), stopping when k >= n.

Pseudocode (Option #5):
  j = 5
  while (j < n/2):
    k = 5
    while (k < n):
        Sum += a[j] * b[k]
        k = k * sqrt(2)
    j = sqrt(3) * j
        
Lines of code (without whitespace/comments):
  - root_multiply_algo: 17
  - main: 4
  Total: 21 lines of code for algorithm execution

Time Complexity:
  Outer loop runs in O(log n) steps (multiplying by sqrt(3) each time)
  Inner loop runs in O(log n) steps (multiplying by sqrt(2) each time)
  Total: O((log n)^2)
"""

# Importing built-in Python modules for math ops and timing
import math
import time

# Main function and direct implementation of Option #5 pseudocode
def root_multiply_algo(a, b, n):
    start = time.perf_counter_ns() # This is a precision timer for the short times we'll see
    
    if n <= 5: # Protects the loop conditions for smaller n values
        print("\nYour n value is too small for this algo.")
        return

    sum_total = 0.0 # Start the sum as a float since calculations involve square roots
    j = 5 # Start of pure pseudocode translation

    while j < n / 2: # Outer loop, until half of n (float over int for accuracy)
      k = 5
      while k < n: # Inner loop, while k is less than our n
          sum_total += a[j] * b[k] # Constant time op contribution of a[j] * b[k] to the total
          k = round(k * math.sqrt(2)) # Updating k by multiplying with sqrt(2) (rounded to maintain accuracy)
      j = round(math.sqrt(3) * j) # Updating j by multiplying with sqrt(3) (rounded), end of pseudocode translation

    elapsed = time.perf_counter_ns() - start # End of time counter for recording
    
    with open("results.csv", "a") as file: # Recording the runtime and sum result for each n
        file.write(f"N value of: {n}, Elapsed time of: {elapsed} nanoseconds, Numerical total of: {sum_total}\n")

    print(f"\nAlgorithm run time: {elapsed} nanoseconds, Result: {sum_total}\n")
    
    return sum_total # For the sole purpose of PyUnit testing

if __name__ == "__main__": # Main that has changeable n values for experiment and execution call
    
    n = 2000
    a = [1.0] * n   # The "a" & "b" values don't affect timing, kept it simple as I needed it to work
    b = [1.0] * n
    
    root_multiply_algo(a, b, n)