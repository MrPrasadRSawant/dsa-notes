# PROBLEM_002_valid_anagram.py
"""
Valid Anagram (LeetCode 242)

Given two strings `s` and `t`, return True if `t` is an anagram of `s`
(same characters, same counts, any order), otherwise False.

Constraints: 1 <= len(s), len(t) <= 5 * 10^4, lowercase English letters.

Example 1: s = "anagram", t = "nagaram" -> True
Example 2: s = "rat",     t = "car"     -> False

Hint: reuse the frequency-counting template from notes.md.
Goal: O(n) time. Follow-up: what if inputs contain Unicode characters?
"""

# ---------- Input vars ----------
s = "anagram"
t = "nagaram"


# ---------- Your solution ----------
def is_anagram(s, t):
    pass


# ---------- Tests ----------
if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("a", "ab") is False
    assert is_anagram("aab", "abb") is False
    print(is_anagram(s, t))
