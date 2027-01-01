"""LeetCode 3. Longest Substring Without Repeating Characters (Medium)

Problem: Find the length of the longest substring that has no repeated
characters.

Approach: Sliding window. Store the last index of each character. When a
character repeats inside the current window, move the window start past its
previous position.

Time complexity: O(n)
Space complexity: O(min(n, alphabet size))

Examples:
    >>> length_of_longest_substring("abcabcbb")
    3
    >>> length_of_longest_substring("bbbbb")
    1
    >>> length_of_longest_substring("pwwkew")
    3
    >>> length_of_longest_substring("dvdf")
    3
    >>> length_of_longest_substring("")
    0
"""


def length_of_longest_substring(s: str) -> int:
    last_seen: dict[str, int] = {}
    start = 0
    best = 0
    for index, char in enumerate(s):
        if char in last_seen and last_seen[char] >= start:
            start = last_seen[char] + 1
        last_seen[char] = index
        best = max(best, index - start + 1)
    return best


if __name__ == "__main__":
    import doctest

    doctest.testmod()
