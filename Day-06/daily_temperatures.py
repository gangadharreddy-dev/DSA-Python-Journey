"""
Day 06: Stack - Daily Temperatures

Problem:
    Given a list of daily temperatures, return a list where each element
    tells how many days you would have to wait until a warmer temperature
    occurs. If there is no future day with a warmer temperature, put 0
    for that day.

Example:
    Input:  [73, 74, 75, 71, 69, 72, 76, 73]
    Output: [1, 1, 4, 2, 1, 1, 0, 0]

    For example, after 75 degrees you wait 4 days for 76 degrees, and
    after the final 73 degrees there is no warmer day, so the answer is 0.

Approach:
    Use a monotonic decreasing stack that stores the indices of days
    whose warmer day has not been found yet. The temperatures at those
    indices stay in decreasing order from the bottom to the top of the
    stack.

    Walk through the days from left to right. While the stack is not
    empty and today's temperature is warmer than the temperature at the
    index on top of the stack, today is the first warmer day for that
    earlier day, so pop it and record the difference in indices. Then
    push today's index and continue. Any indices left on the stack at
    the end never see a warmer day, so their answers stay 0.

    Each index is pushed and popped at most once, so the whole scan is
    linear even though there is a while loop inside the for loop.

Complexity:
    Time:  O(n), where n is the number of days. Each index enters and
           leaves the stack at most once.
    Space: O(n) in the worst case, when temperatures keep decreasing
           and every index stays on the stack.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return, for each day, the wait in days for a warmer temperature."""
    answer: list[int] = [0] * len(temperatures)
    stack: list[int] = []  # Indices with decreasing temperatures.

    for today, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous_day = stack.pop()
            answer[previous_day] = today - previous_day
        stack.append(today)

    return answer


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1,
        1,
        4,
        2,
        1,
        1,
        0,
        0,
    ]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([60, 50, 40, 30]) == [0, 0, 0, 0]
    assert daily_temperatures([70, 70, 70]) == [0, 0, 0]
    assert daily_temperatures([75]) == [0]
    assert daily_temperatures([]) == []

    print("All test cases passed.")
