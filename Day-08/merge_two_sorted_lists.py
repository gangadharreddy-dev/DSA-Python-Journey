"""
Day 08: Linked Lists - Merge Two Sorted Lists

Problem:
    You are given the heads of two singly linked lists, list1 and list2,
    where the values in each list are already in non-decreasing order.
    Merge the two lists into a single sorted linked list by reusing the
    existing nodes, and return the head of the merged list.

Example:
    list1 = 1 -> 2 -> 4
    list2 = 1 -> 3 -> 4
    result = 1 -> 1 -> 2 -> 3 -> 4 -> 4

    list1 = (empty), list2 = (empty)  ->  (empty)
    list1 = (empty), list2 = 0        ->  0

Approach:
    Walk through both lists with two pointers, always attaching the
    smaller current node to the tail of the merged list. A dummy head
    node makes handling the first node uniform, so there is no special
    case for an empty result. When one list runs out, attach the rest
    of the other list in one step, since it is already sorted.

Complexity:
    Time:  O(n + m), where n and m are the lengths of the two lists;
           each node is visited once.
    Space: O(1) extra space; the existing nodes are relinked in place.
"""

from __future__ import annotations


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def merge_two_sorted_lists(
    list1: ListNode | None, list2: ListNode | None
) -> ListNode | None:
    """Merge two sorted linked lists into one sorted list, in place."""
    dummy = ListNode()
    tail = dummy

    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    # At most one list still has nodes left, and they are already sorted.
    tail.next = list1 if list1 is not None else list2
    return dummy.next


def build_list(values: list[int]) -> ListNode | None:
    """Build a linked list from a Python list (helper for the tests)."""
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Convert a linked list back to a Python list (helper for the tests)."""
    values: list[int] = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    assert to_list(
        merge_two_sorted_lists(build_list([1, 2, 4]), build_list([1, 3, 4]))
    ) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_sorted_lists(build_list([]), build_list([]))) == []
    assert to_list(merge_two_sorted_lists(build_list([]), build_list([0]))) == [0]
    assert to_list(merge_two_sorted_lists(build_list([-5, 2]), build_list([]))) == [-5, 2]
    assert to_list(
        merge_two_sorted_lists(build_list([1, 1, 1]), build_list([1, 1]))
    ) == [1, 1, 1, 1, 1]
    assert to_list(
        merge_two_sorted_lists(build_list([5, 6, 7]), build_list([1, 2, 3]))
    ) == [1, 2, 3, 5, 6, 7]
    print("All tests passed.")
