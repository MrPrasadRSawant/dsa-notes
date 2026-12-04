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

"""
==================== ASSIST REVIEW (2026-12-04T13:14:51Z) ====================
Result: CORRECT. All 3 asserts pass.

Approach: one pass, dictionary value -> index. For each n, look up target - n
among EARLIER elements, then store n. Time O(n), Space O(n).

Feedback:
1. Bug risk: `lookup.get(target - n, None) is not None` works because you
   compared with None (index 0 is not skipped). Good - avoids the falsy-0 trap
   from the notes. Simpler/clearer: `if target - n in lookup:`.
2. Calls lookup.get twice; store `j = lookup.get(target - n)` or use `in`
   then `lookup[target - n]`.
3. Function returns None implicitly if no pair exists; fine here since an
   answer is guaranteed, but `return []` makes that explicit.
4. Duplicates ([3, 3]) work because you check before storing.

Cleaner version:
    def two_sum(nums, target):
        seen = {}
        for i, n in enumerate(nums):
            need = target - n
            if need in seen:
                return [seen[need], i]
            seen[n] = i
        return []
==============================================================================
"""
