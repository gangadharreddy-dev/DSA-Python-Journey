"""
Day 11: Graphs - Number of Islands

Problem
-------
You are given a rectangular grid made of the characters "1" (land) and
"0" (water). Land cells that touch each other horizontally or vertically
belong to the same island; diagonal contact does not connect them.
Return how many separate islands the grid contains.

Example:
    grid = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
    ]
    The land in the top-left corner forms one island, and the land on
    the right forms another, so the answer is 2.

Approach
--------
Treat the grid as a graph where each land cell is a node connected to
its land neighbours above, below, left, and right. Scan every cell;
whenever an unvisited land cell is found, it starts a new island, so
increase the count by one and explore the whole island with
breadth-first search (BFS) using a queue. Marking each land cell as
visited when it enters the queue guarantees every cell is processed
once and no island is counted twice.

Complexity
----------
Time:  O(rows * cols) - each cell is examined a constant number of
       times during the scan and the BFS visits.
Space: O(rows * cols) in the worst case for the visited set and the
       BFS queue (for example, when the whole grid is one island).
"""

from __future__ import annotations

from collections import deque


def num_islands(grid: list[list[str]]) -> int:
    """Return the number of islands in ``grid`` of "1"/"0" cells."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()
    islands = 0

    for start_row in range(rows):
        for start_col in range(cols):
            if grid[start_row][start_col] != "1":
                continue
            if (start_row, start_col) in visited:
                continue

            # A land cell we have not reached before starts a new island.
            islands += 1
            queue: deque[tuple[int, int]] = deque([(start_row, start_col)])
            visited.add((start_row, start_col))

            while queue:
                row, col = queue.popleft()
                for next_row, next_col in (
                    (row - 1, col),
                    (row + 1, col),
                    (row, col - 1),
                    (row, col + 1),
                ):
                    if not (0 <= next_row < rows and 0 <= next_col < cols):
                        continue
                    if grid[next_row][next_col] != "1":
                        continue
                    if (next_row, next_col) in visited:
                        continue
                    visited.add((next_row, next_col))
                    queue.append((next_row, next_col))

    return islands


if __name__ == "__main__":
    # Example from the problem statement: two islands.
    assert num_islands(
        [
            ["1", "1", "0", "0"],
            ["1", "0", "0", "1"],
            ["0", "0", "1", "1"],
        ]
    ) == 2

    # One island covering the whole grid.
    assert num_islands(
        [
            ["1", "1", "1"],
            ["1", "1", "1"],
        ]
    ) == 1

    # All water: no islands.
    assert num_islands(
        [
            ["0", "0"],
            ["0", "0"],
        ]
    ) == 0

    # Diagonal contact does not connect land cells.
    assert num_islands(
        [
            ["1", "0"],
            ["0", "1"],
        ]
    ) == 2

    # A checkerboard: every land cell is its own island.
    assert num_islands(
        [
            ["1", "0", "1"],
            ["0", "1", "0"],
            ["1", "0", "1"],
        ]
    ) == 5

    # Single cells and empty input.
    assert num_islands([["1"]]) == 1
    assert num_islands([["0"]]) == 0
    assert num_islands([]) == 0

    print("All tests passed.")
