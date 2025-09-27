# Project 1: Asymptotic Analysis

Submission of my project 1 on asymptotic analysis.

## Execution Commands
- Main Script: python3 Project1_RM.py
- Test Script: python3 Project1_RM_test.py OR python3 -m unittest Project1_RM_test.py

## Directions

Project1_RM:
- If your Python is up to date, there should be nothing to be done extra here. "math" and "time" are built in libraries. Directly translated from its Java P1 appearance.
- If you intend to run and play around with the values, you can go into the "main" at the bottom and set "n" to equal whatever number you'd like. A csv file is then generated and all subsequent runs are stored in there.
- This doesn't run with arguments off the cmd line as the assignment didn't ask for it and honestly it wasn't needed.

Project1_RM_test:
- This is our PyUnit testing file. Make sure that both the algo script and this one are in the same folder before you run it.

Overall:
- Both files each have a description at the top and comments throughout to make understanding the code easier.
- Both have been tested and are confirmed to work even if executing through a Windows cmd prompt.
- I've included screenshots of both plots outside of the doc in case they're hard to read and the alternate values of "n" for the second plot.

## Code Fun Notes

- Round was our best option without aggressively adding a floor or ceiling not present in the pseudocode. It helped avoid issues when the numbers got strange without affecting iteration runs too much. We tried to keep the code as mathematically close.
- I did that in the main for the arrays to make them usable now, as we needed something simple that again would not affect the code too much.
- Also thought of including an extra loop to iterate through different values of "n" automatically, but decided against it to keep it as pure as possible.