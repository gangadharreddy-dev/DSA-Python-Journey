"""
Day 05: Sliding Window

Problem: Longest Substring Without Repeating Characters

Given a string, find the length of the longest substring (a contiguous
run of characters) in which no character appears more than once.

Example:
    Input:  "abcabcbb"
    Output: 3   ("abc" is the longest such substring)

Approach:
    Use a sliding window [left, right] that always contains distinct
    characters. Move `right` one step at a time and remember the most
    recent index of each character in a dictionary. When the character
    at `right` was last seen inside the current window, jump `left`
    just past that previous occurrence so the window stays valid.
    Track the widest window seen along the way.

Complexity:
    Time:  O(n) - each index is visited once as `right`, and `left`
           only ever moves forward.
    Space: O(min(n, alphabet size)) - one entry per distinct character.
"""


def length_of_longest_substring(s: str) -> int:
    """Return the length of the longest substring with all distinct chars."""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0

    for right, char in enumerate(s):
        # If char already appears inside the window, shrink from the left.
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)

    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("au") == 2
    assert length_of_longest_substring("dvdf") == 3
    assert length_of_longest_substring("abcdef") == 6
    print("All tests passed.")
