"""
Largest of Three Numbers
Difficulty: Easy        Topic: Conditions        Time: 10 minutes

PROBLEM
Given three integers a, b and c, return the largest of them.

FUNCTION SIGNATURE
    def largest_of_three(a, b, c):

INPUT
    a, b, c   three integers (can be negative, can be equal)

OUTPUT
    The largest value among the three.

EXAMPLES
    largest_of_three(3, 9, 5)     ->  9
    largest_of_three(10, 2, 7)    ->  10
    largest_of_three(1, 2, 8)     ->  8
    largest_of_three(4, 4, 4)     ->  4
    largest_of_three(-5, -2, -9)  ->  -2

NOTES
    - Solve it with if / elif / else first. Do NOT use max() yet.
    - Then write a second version using max() and compare.
    - Make sure two equal largest values (e.g. 7, 7, 3) still work.

FOLLOW-UP (interviewer will ask)
    - How many comparisons does your solution make at most?
    - How would you extend it to a list of any length?

YOUR TASK (6-step method)
    1. Write 3 examples as comments below (normal, edge, tricky).
    2. Write the steps in plain English.
    3. Name the pattern.
    4. Write pseudo-code as comments.
    5. Code it, running after every few lines.
    6. Test the tricky cases (all equal, negatives, two equal largest).
"""

# --- examples -------------------------------------------------------------

# normal = (5,7,99)
# edge = (-5,-2,-9)
# tricky= (7,7,3)


# --- plain English steps --------------------------------------------------

# create one new variable and compare between two inputs whatever you find largest among two
# store them in that third new variable, repeat same with other 


# --- solution 1: if / elif / else -----------------------------------------
def largest_of_three(a, b, c):
    if a>b:
        largest = a
    else:
        largest=b

    if c>largest:
        largest=c
    return largest


# --- solution 2: using max() ----------------------------------------------
# Time: O(1) for 3 values (O(n) for n values), Space: O(1)
def largest_of_three_max(a, b, c):
    return max(a, b, c)


# --- solution 3: list of any length (YOUR TURN) ---------------------------
# PROBLEM: given a non-empty list of integers, return the largest one.
#   largest_in_list([3, 9, 5])        -> 9
#   largest_in_list([-5, -2, -9])     -> -2
#   largest_in_list([7])              -> 7      (one item)
#   largest_in_list([2, 8, 8, 1, 8])  -> 8      (repeats)
# Do NOT use max(). Use a for loop and a "largest so far" variable.
#
# Plain English steps (write yours here):
#   1.
#   2.
#   3.
#
# Time: ?    Space: ?
def largest_in_list(nums):
    largest = nums[0]
    for num in nums:
        if num>largest:
            largest = num
    return largest


# --- tests (add more of your own) -----------------------------------------
assert largest_in_list([3, 9, 5]) == 9
assert largest_in_list([-5, -2, -9]) == -2
assert largest_in_list([7]) == 7
assert largest_in_list([2, 8, 8, 1, 8]) == 8
assert largest_in_list([10, 2, 7, 1, 0, -4]) == 10
assert largest_of_three(3, 9, 5) == 9
assert largest_of_three(10, 2, 7) == 10
assert largest_of_three(1, 2, 8) == 8
assert largest_of_three(4, 4, 4) == 4
assert largest_of_three(-5, -2, -9) == -2
assert largest_of_three(7, 7, 3) == 7

# same tests again for the max() version
assert largest_of_three_max(3, 9, 5) == 9
assert largest_of_three_max(10, 2, 7) == 10
assert largest_of_three_max(1, 2, 8) == 8
assert largest_of_three_max(4, 4, 4) == 4
assert largest_of_three_max(-5, -2, -9) == -2
assert largest_of_three_max(7, 7, 3) == 7
print("all tests passed")
