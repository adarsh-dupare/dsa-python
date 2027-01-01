"""LeetCode 21. Merge Two Sorted Lists (Easy)

Problem: Merge two sorted singly linked lists into one sorted linked list.

Approach: Use a dummy node and a tail pointer. Repeatedly attach the smaller
head, then attach the remaining part of the other list.

Time complexity: O(n + m)
Space complexity: O(1)

Examples:
    >>> to_list(merge_two_lists(build_list([1, 2, 4]), build_list([1, 3, 4])))
    [1, 1, 2, 3, 4, 4]
    >>> to_list(merge_two_lists(None, build_list([0])))
    [0]
    >>> to_list(merge_two_lists(None, None))
    []
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next


def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 is not None else l2
    return dummy.next


def build_list(values: list[int]) -> ListNode | None:
    """Helper used by tests to build a linked list from a Python list."""
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Helper used by tests to convert a linked list back to a Python list."""
    result: list[int] = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    import doctest

    doctest.testmod()
