# Arrays & Hashing

## What it is

A Python list stores values by position. A set remembers which values appeared. A dictionary connects each value to information such as its count or its earlier index.

## When to use (signals in a problem)

Use a set for “have I seen this?” Use a dictionary for “how many times?” or “at which index?” For Two Sum, a value `x` needs a partner equal to `target - x`.

## Core template (Python)

```python
counts = {}
for x in nums:
    counts[x] = counts.get(x, 0) + 1
```

Trace the dictionary after each value in `[4, 2, 4]`:

| Value read | Counts after the update |
| --- | --- |
| `4` | `{4: 1}` |
| `2` | `{4: 1, 2: 1}` |
| `4` | `{4: 2, 2: 1}` |

`counts.get(x, 0)` reads the previous count, using zero for a new key. The assignment writes the increased count back.

In Two Sum, change what the dictionary remembers: store each earlier value’s index. With target 9, seeing 7 means looking up 2.

## Complexity (time/space)

Big-O describes how cost grows with input size. List indexing takes O(1), while searching a list by value can take O(n). Set membership and dictionary lookup take O(1) on average. Counting n items takes O(n) expected time and O(k) extra space for k distinct values.

## Common mistakes

- `counts[x] += 1` raises KeyError the first time x appears unless you initialize the count.
- In Two Sum, check for the partner before storing the current index to avoid using one element twice.
- Test dictionary membership with `key in seen`. Index 0 is a valid answer and is falsy in Python.

## Practice problems (name, link, status)

| Name | Link | Status |
| --- | --- | --- |
| Two Sum | [Problem](https://leetcode.com/problems/two-sum/) | In progress (`PROBLEM_001_two_sum.py`) |
| Valid Anagram | [Problem](https://leetcode.com/problems/valid-anagram/) | New (`PROBLEM_002_valid_anagram.py`) |
| Contains Duplicate | [Problem](https://leetcode.com/problems/contains-duplicate/) | New (`PROBLEM_003_contains_duplicate.py`) |

## Key takeaways

Choose what to store based on what the question asks you to return. A count and an index answer different questions.
