"""
C24. Even or Odd
Difficulty: Easy        Topic: Math, Conditions        Time: 10 minutes

PROBLEM
Given an integer n, return "Even" if n is even, otherwise return "Odd".

FUNCTION SIGNATURE
    def even_or_odd(n):

INPUT
    n   an integer (can be negative or zero)

OUTPUT
    The string "Even" or "Odd".

EXAMPLES
    even_or_odd(8)   ->  "Even"
    even_or_odd(7)   ->  "Odd"
    even_or_odd(0)   ->  "Even"
    even_or_odd(-3)  ->  "Odd"

NOTES
    - Zero counts as even.
    - Think about negative numbers before you submit.

FOLLOW-UP (interviewer will ask)
    - What does n % 2 give for -3 in Python? Is it the same in Java or C?
    - Can you do it without the % operator?

YOUR TASK (6-step method)
    1. Write 3 examples as comments below (normal, edge, tricky).
    2. Write the steps in plain English.
    3. Name the pattern.
    4. Write pseudo-code as comments.
    5. Code it, running after every few lines.
    6. Test the tricky case.
"""

# --- examples -------------------------------------------------------------
# normal:  8  -> "Even"     (8 / 2 leaves nothing over)
# normal:  7  -> "Odd"      (7 / 2 leaves 1 over)
# edge:    0  -> "Even"     (zero counts as even)
# tricky: -3  -> "Odd"      (Python: -3 % 2 is 1, so negatives work too)

# --- plain English steps --------------------------------------------------
# 1. Divide n by 2 and look at the remainder (that is what % gives).
# 2. If the remainder is 0, return "Even". Otherwise return "Odd".

# Pattern: simple condition (if / else) using the remainder operator %.
# Pseudo-code:
#   if n % 2 is 0  -> return "Even"
#   else           -> return "Odd"

# --- solution -------------------------------------------------------------
# Time: O(1), Space: O(1)
def even_or_odd(n):
    if n%2==0:
        return "Even"
    else:
        return "Odd"


# --- tests (add more of your own) -----------------------------------------
assert even_or_odd(8) == "Even"
assert even_or_odd(7) == "Odd"
assert even_or_odd(0) == "Even"
assert even_or_odd(-3) == "Odd"
assert even_or_odd(0) == "Even"
print("all tests passed")
