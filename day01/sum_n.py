"""
Sum of the First N Numbers
Difficulty: Easy        Topic: Loops, Math        Time: 10 minutes

PROBLEM
Given a positive integer n, return the sum of all integers from 1 to n
(inclusive).

FUNCTION SIGNATURE
    def sum_to_n(n):

INPUT
    n   an integer, n >= 0

OUTPUT
    The sum 1 + 2 + ... + n as an integer. For n = 0 return 0.

EXAMPLES
    sum_to_n(5)    ->  15        (1+2+3+4+5)
    sum_to_n(1)    ->  1
    sum_to_n(0)    ->  0
    sum_to_n(100)  ->  5050

CONSTRAINTS
    0 <= n <= 1,000,000

FOLLOW-UP (interviewer will ask)
    - What is the time complexity of your loop?
    - Is there a formula that needs no loop? What is its complexity?
    - Write BOTH versions and show they give the same answer for n = 0..100.

YOUR TASK (6-step method)
    1. Write 3 examples as comments below (normal, edge, tricky).
    2. Write the steps in plain English.
    3. Name the pattern.
    4. Write pseudo-code as comments.
    5. Code the loop version first, then the formula version.
    6. Test the edge case n = 0.
"""

# --- examples -------------------------------------------------------------


# --- plain English steps --------------------------------------------------


# --- solution 1: loop -----------------------------------------------------
def sum_to_n(n):
    total=0
    for i in range(1,n+1):
        total = total+i
    return total


# --- solution 2: formula --------------------------------------------------
def sum_to_n_formula(n):
    return n * (n + 1) // 2


# --- tests (add more of your own) -----------------------------------------
assert sum_to_n(5) == 15
assert sum_to_n(1) == 1
assert sum_to_n(0) == 0
assert sum_to_n(100) == 5050
for i in range(101):
    assert sum_to_n(i) == sum_to_n_formula(i)
print("all tests passed")
