"""Day 04: Two Pointers

Problem:
    Given a list of integers sorted in non-decreasing order and a target
    value, return the indices of two different numbers that add up to the
    target. Return an empty list if no such pair exists.

Approach:
    Place one pointer at the start and another at the end. If their sum is
    too small, move the left pointer right to increase the sum. If their sum
    is too large, move the right pointer left to decrease the sum. Because
    the list is sorted, this safely eliminates one value at each step.

Time complexity: O(n), where n is the number of values.
Space complexity: O(1), excluding the returned list.
"""


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    """Return indices of two numbers in a sorted list that sum to target."""
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [left, right]
        if current_sum < target:
            left += 1
        else:
            right -= 1

    return []


if __name__ == "__main__":
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum_sorted([1, 2, 3, 4, 6], 6) == [1, 3]
    assert two_sum_sorted([-3, 0, 2, 5], 2) == [0, 3]
    assert two_sum_sorted([1, 2, 3], 10) == []
    assert two_sum_sorted([], 0) == []

    print("All tests passed.")
