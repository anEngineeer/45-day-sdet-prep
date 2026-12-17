"""
C37. Swap Two Variables
Difficulty: Easy        Topic: Variables        Time: 10 minutes

PROBLEM
Given two variables a and b, swap their values.

FUNCTION SIGNATURE
    def swap(a, b):

INPUT
    a, b   two values (integers to start with)

OUTPUT
    A tuple (a, b) with the values swapped.

EXAMPLES
    swap(5, 9)      ->  (9, 5)
    swap(-1, 4)     ->  (4, -1)
    swap(7, 7)      ->  (7, 7)
    swap(0, 100)    ->  (100, 0)

NOTES
    - Solve it with a third (temporary) variable first.
    - Then solve it the Python way, with no temporary variable.
    - Bonus: swap using arithmetic (a = a + b ...). Why do interviewers
      still prefer the temp-variable version in real code?

FOLLOW-UP (interviewer will ask)
    - Does your solution work for strings? For a list and a number?
    - What is the time and space complexity?

YOUR TASK (6-step method)
    1. Write 3 examples as comments below (normal, edge, tricky).
    2. Write the steps in plain English.
    3. Name the pattern.
    4. Write pseudo-code as comments.
    5. Code both versions, running after every few lines.
    6. Test the tricky case (a and b equal).
"""

# --- examples -------------------------------------------------------------


# --- plain English steps --------------------------------------------------


# --- solution 1: temp variable --------------------------------------------
def swap(a, b):
    c=a
    a=b
    b=c
    return (a,b)


# --- solution 2: no temp variable -----------------------------------------
def swap_pythonic(a, b):
    a,b = b,a
    return (a,b)


# --- tests (add more of your own) -----------------------------------------
assert swap(5, 9) == (9, 5)
assert swap(-1, 4) == (4, -1)
assert swap(7, 7) == (7, 7)
assert swap(0, 100) == (100, 0)
assert swap_pythonic(5, 9) == (9, 5)
assert swap_pythonic("x", "y") == ("y", "x")
print("all tests passed")
