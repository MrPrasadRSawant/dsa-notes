# PROBLEM_003_contains_duplicate.py
"""
Contains Duplicate (LeetCode 217)

Given a list of integers `nums`, return True if any value appears at least
twice, and False if every element is distinct.

Example 1: nums = [1, 2, 3, 1]              ->  True
Example 2: nums = [1, 2, 3, 4]              ->  False
Example 3: nums = [1, 1, 1, 3, 3, 4, 3, 2]  ->  True

Hint: notes.md says use a set for "have I seen this?".
Goal: O(n) time. Try to stop as soon as the first duplicate is found.
Bonus: write a second version using len(set(nums)) and compare.
"""

# ---------- Input vars ----------
nums = [1, 2, 3, 1]


# ---------- Your solution ----------
def contains_duplicate(nums):
    pass


# ---------- Tests ----------
if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2]) is True
    assert contains_duplicate([]) is False
    assert contains_duplicate([-1, -1]) is True
    print(contains_duplicate(nums))
