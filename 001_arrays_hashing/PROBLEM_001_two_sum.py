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
        need = target - n      
        look_value = lookup.get(need, None)  
        if need in lookup:
            return [look_value, i]
        lookup[n] = i
    return []

# ---------- Tests ----------
if __name__ == "__main__":
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]
    assert sorted(two_sum([3, 3], 6)) == [0, 1]
    assert sorted(two_sum([-3, 4, 3, 90], 0 )) == [0, 2]
    print(two_sum(nums, target))


"""
=== ASSISTANCE REVIEW (2026-12-04T13:17:43Z) ===
Verdict: CORRECT. Passes all three examples. Time O(n), Space O(n).

How your solution works:
  For each (i, n) you ask "have I already seen target - n?" If yes, return
  [that earlier index, i]. If not, remember n -> i. Checking BEFORE storing
  means one element is never used twice (so [3, 3], 6 works).

Trace for nums=[2, 7, 11, 15], target=9:
  i=0, n=2 : lookup.get(7) -> None   -> store {2: 0}
  i=1, n=7 : lookup.get(2) -> 0      -> return [0, 1]

Suggestions:
  1. Calling lookup.get(target - n) twice is wasteful. Prefer:
         need = target - n
         if need in lookup:
             return [lookup[need], i]
     "in" is clearer than "is not None" and mirrors the note in notes.md
     (membership test, since index 0 is falsy).
  2. Add a final "return []" so the function never silently returns None
     if no pair exists.
  3. Edge cases worth testing: negatives ([-3, 4, 3, 90], 0 -> [0, 2]),
     and duplicates ([3, 3], 6).
"""

"""
===== ASSIST REVIEW: 2026-12-10T05:10:09+05:30 =====
Result: PASS (4/4 tests)
Your approach: One pass with a dict value->index; for each n look up target - n, else store n.
Time / Space: O(n) / O(n)
Bugs / missed edge cases: none. The earlier suggestions are applied (return [] fallback, negatives test).
  Minor: look_value = lookup.get(need, None) is computed before the "in" check; the "in" check already
  guards it, so use [lookup[need], i] and drop the extra variable. Duplicates ([3, 3]) are covered.
Better / optimal approach: This is optimal for unsorted input: O(n) time, O(n) space. Sort plus
  two pointers is O(n log n) time with O(1) extra space, but it loses the original indices unless
  you sort index pairs, so the hash map is preferred.
Key takeaway: Use a dict for "have I seen the complement?" in O(1). Check before storing so an
  element is never reused, and use "in" (not truthiness) because index 0 is falsy (notes.md).
"""
