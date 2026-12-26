"""
Day 07: Binary Search - Search in a Rotated Sorted Array

Problem:
    An array of distinct integers was sorted in ascending order and then
    rotated at some unknown pivot. For example, [0, 1, 2, 4, 5, 6, 7] might
    become [4, 5, 6, 7, 0, 1, 2]. Given such a rotated array and a target
    value, return the index of the target if it is present, otherwise -1.

    The solution must run in O(log n) time, so a plain linear scan is not
    acceptable.

Example:
    nums = [4, 5, 6, 7, 0, 1, 2], target = 0  ->  4
    nums = [4, 5, 6, 7, 0, 1, 2], target = 3  ->  -1
    nums = [1], target = 0                    ->  -1

Approach:
    Use binary search, but at each step first work out which half of the
    current range is still in sorted order. In a rotated sorted array, at
    least one half is always sorted.

    - If nums[lo] <= nums[mid], the left half [lo, mid] is sorted. If the
      target lies inside that range, search there; otherwise search right.
    - Otherwise the right half [mid, hi] is sorted. If the target lies
      inside that range, search there; otherwise search left.

    Each step discards half of the remaining range, just like ordinary
    binary search.

Time complexity:  O(log n) - the search range halves every iteration.
Space complexity: O(1)     - only a few index variables are used.
"""


def search(nums: list[int], target: int) -> int:
    """Return the index of target in a rotated sorted array, or -1."""
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if nums[mid] == target:
            return mid

        if nums[lo] <= nums[mid]:
            # Left half [lo, mid] is sorted.
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            # Right half [mid, hi] is sorted.
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    return -1


if __name__ == "__main__":
    # Target in the second (wrapped-around) part of the array.
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    # Target not present.
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    # Single element, target missing and present.
    assert search([1], 0) == -1
    assert search([1], 1) == 0
    # Target in the first part, and at both ends.
    assert search([4, 5, 6, 7, 0, 1, 2], 5) == 1
    assert search([4, 5, 6, 7, 0, 1, 2], 4) == 0
    assert search([4, 5, 6, 7, 0, 1, 2], 2) == 6
    # Array that was not rotated at all.
    assert search([1, 2, 3, 4, 5], 4) == 3
    # Two elements, rotated.
    assert search([2, 1], 1) == 1
    assert search([2, 1], 2) == 0
    # Empty array.
    assert search([], 5) == -1

    print("All tests passed.")
