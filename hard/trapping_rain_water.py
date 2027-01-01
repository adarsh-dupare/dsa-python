"""LeetCode 42. Trapping Rain Water (Hard)

Problem: Given non-negative integers that show elevation at each point, find
how much rain water can be trapped after raining.

Approach: Two pointers from both ends. The side with the lower wall decides
how much water sits on that bar. Track the maximum wall height seen on each
side and add the difference.

Time complexity: O(n)
Space complexity: O(1)

Examples:
    >>> trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
    6
    >>> trap([4, 2, 0, 3, 2, 5])
    9
    >>> trap([])
    0
    >>> trap([1, 2, 3])
    0
"""


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


if __name__ == "__main__":
    import doctest

    doctest.testmod()
