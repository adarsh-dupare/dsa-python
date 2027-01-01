"""LeetCode 20. Valid Parentheses (Easy)

Problem: Check if a string made of '()[]{}' has correctly opened and closed
brackets in the right order.

Approach: Use a stack. Push opening brackets. On a closing bracket, the top of
the stack must be the matching opening bracket.

Time complexity: O(n)
Space complexity: O(n)

Examples:
    >>> is_valid("()")
    True
    >>> is_valid("()[]{}")
    True
    >>> is_valid("([)]")
    False
    >>> is_valid("{[]}")
    True
    >>> is_valid("(")
    False
    >>> is_valid("")
    True
"""


def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            return False
    return not stack


if __name__ == "__main__":
    import doctest

    doctest.testmod()
