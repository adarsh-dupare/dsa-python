"""LeetCode 49. Group Anagrams (Medium)

Problem: Group a list of strings so that words that are anagrams of each other
are in the same group.

Approach: Two words are anagrams if their sorted forms are equal. Use the
sorted word as a dictionary key and collect words in lists.

Time complexity: O(n * k log k), where n is the number of words and k is the
maximum word length.
Space complexity: O(n * k)

Examples:
    >>> [sorted(group) for group in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])]
    [['ate', 'eat', 'tea'], ['nat', 'tan'], ['bat']]
    >>> group_anagrams([""])
    [['']]
    >>> group_anagrams(["a"])
    [['a']]
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = defaultdict(list)
    for word in strs:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


if __name__ == "__main__":
    import doctest

    doctest.testmod()
