# PROBLEM_001_two_sum.py
"""
Two Sum (LeetCode 1)

Given a list of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`.

- Exactly one valid answer exists.
- You may not use the same element twice.
- The answer can be returned in any order.

Example 1: nums = [2, 7, 11, 15], target = 9  ->  [0, 1]   (2 + 7 = 9)
Example 2: nums = [3, 2, 4],      target = 6  ->  [1, 2]
Example 3: nums = [3, 3],         target = 6  ->  [0, 1]
"""

# ---------- Input vars ----------
nums = [2, 7, 11, 15]
target = 9


# ---------- Your solution ----------
def two_sum(nums, target):
    lookup = {}
    for i, n in enumerate(nums):
        if lookup.get(target - n, None) is not None:
            return [lookup.get(target - n), i]

        lookup[n] = i

# ---------- Tests ----------
if __name__ == "__main__":
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]
    assert sorted(two_sum([3, 3], 6)) == [0, 1]
    print(two_sum(nums, target))
