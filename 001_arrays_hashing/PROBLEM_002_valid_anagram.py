# PROBLEM_002_valid_anagram.py
"""
Valid Anagram (LeetCode 242)

Given two strings `s` and `t`, return True if `t` is an anagram of `s`,
otherwise False. An anagram uses exactly the same characters with the
same counts, in any order.

Example 1: s = "anagram", t = "nagaram"  ->  True
Example 2: s = "rat",     t = "car"      ->  False
Example 3: s = "aab",     t = "abb"      ->  False  (same letters, different counts)

Hint: reuse the frequency-counting template from notes.md.
Goal: O(n) time. Think about an early exit when lengths differ.
"""

# ---------- Input vars ----------
s = "anagram"
t = "nagaram"


# ---------- Your solution ----------
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    if len(s) == 0 and len(t) == 0:
        return True

    
    


# ---------- Tests ----------
if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("aab", "abb") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "ab") is False
    print(is_anagram(s, t))
