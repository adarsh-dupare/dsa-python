"""LeetCode 1. Two Sum (Easy)

Problem: Given a list of integers and a target, return the indexes of the two
numbers that add up to the target. Each input has exactly one answer.

Approach: Keep a hash map of value -> index while scanning left to right.
For each number, check if its complement (target - number) was already seen.

Time complexity: O(n)
Space complexity: O(n)

Examples:
    >>> two_sum([2, 7, 11, 15], 9)
    [0, 1]
    >>> two_sum([3, 2, 4], 6)
    [1, 2]
    >>> two_sum([3, 3], 6)
    [0, 1]
    >>> two_sum([1, 2], 10)
    []
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return []


if __name__ == "__main__":
    import doctest

    doctest.testmod()
