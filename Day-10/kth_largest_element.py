"""
Day 10: Heaps - Kth Largest Element in an Array

Problem
-------
Given a list of integers and a positive integer k, return the kth largest
value in the list. Duplicates count as separate entries, so in [5, 5, 1]
the 2nd largest value is 5, not 1.

Example:
    nums = [3, 2, 1, 5, 6, 4], k = 2
    Sorted descending: [6, 5, 4, 3, 2, 1], so the answer is 5.

Approach
--------
Sorting the whole list works but costs O(n log n) even when k is small.
Instead, keep a min-heap holding only the k largest values seen so far.
Push each value onto the heap; whenever the heap grows beyond size k,
pop its smallest value, since that value can no longer be among the
k largest. At the end, the heap contains exactly the k largest values,
and its smallest element - the root of the min-heap - is the kth largest.

This is also the right shape for streaming data, where values arrive one
at a time and only the current top k need to be remembered.

Complexity
----------
Time:  O(n log k), where n is the length of the list - each of the n
       values causes at most one push and one pop on a heap of size k.
Space: O(k) for the heap.
"""

from __future__ import annotations

import heapq


def kth_largest(nums: list[int], k: int) -> int:
    """Return the kth largest value in ``nums`` (duplicates count)."""
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    heap: list[int] = []
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


if __name__ == "__main__":
    # Example: 2nd largest of [3, 2, 1, 5, 6, 4] is 5.
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5

    # k = 1 gives the maximum, k = len(nums) gives the minimum.
    assert kth_largest([3, 2, 1, 5, 6, 4], 1) == 6
    assert kth_largest([3, 2, 1, 5, 6, 4], 6) == 1

    # Duplicates count as separate entries.
    assert kth_largest([5, 5, 1], 2) == 5
    assert kth_largest([7, 7, 7, 7], 3) == 7

    # Negative values work the same way.
    assert kth_largest([-1, -5, 0, -3], 2) == -1

    # Single element list.
    assert kth_largest([42], 1) == 42

    # Out-of-range k is rejected.
    for bad_k in (0, 4):
        try:
            kth_largest([1, 2, 3], bad_k)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for k={bad_k}")

    print("All tests passed.")
