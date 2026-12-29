"""
Day 09: Trees - Diameter of a Binary Tree

Problem
-------
Given the root of a binary tree, return the length of the longest path
between any two nodes in the tree. The path may or may not pass through
the root, and its length is measured in edges, not nodes.

Example:
    Tree:        1
                / \\
               2   3
              / \\
             4   5
    The longest path is 4 -> 2 -> 1 -> 3, so the diameter is 3 edges.

Approach
--------
Do a single depth-first search. For every node, the helper returns the
height of that subtree (in edges, where an empty subtree has height -1
and a leaf has height 0). While computing heights, the best path passing
through a node is left_height + right_height + 2 edges, so we keep a
running maximum of that value across all nodes. That maximum is the
diameter, because every path has a highest node where it can be counted.

Complexity
----------
Time:  O(n), where n is the number of nodes - each node is visited once.
Space: O(h) for the recursion stack, where h is the height of the tree
       (O(n) in the worst case of a skewed tree).
"""

from __future__ import annotations


class TreeNode:
    """A node in a binary tree."""

    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def diameter_of_binary_tree(root: TreeNode | None) -> int:
    """Return the diameter (longest path, in edges) of a binary tree."""
    best = 0

    def height(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return -1
        left_height = height(node.left)
        right_height = height(node.right)
        # Longest path whose highest node is `node`.
        best = max(best, left_height + right_height + 2)
        return max(left_height, right_height) + 1

    height(root)
    return best


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build a binary tree from a level-order list (None = missing node)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue: list[TreeNode] = [root]
    index = 1
    while queue and index < len(values):
        node = queue.pop(0)
        for side in ("left", "right"):
            if index >= len(values):
                break
            value = values[index]
            index += 1
            if value is not None:
                child = TreeNode(value)
                setattr(node, side, child)
                queue.append(child)
    return root


if __name__ == "__main__":
    # Example tree: diameter is 3 (4 -> 2 -> 1 -> 3).
    assert diameter_of_binary_tree(build_tree([1, 2, 3, 4, 5])) == 3

    # Empty tree and single node have no edges.
    assert diameter_of_binary_tree(None) == 0
    assert diameter_of_binary_tree(TreeNode(1)) == 0

    # A straight chain of 4 nodes: diameter is 3.
    chain = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
    assert diameter_of_binary_tree(chain) == 3

    # Longest path does not pass through the root:
    # left subtree is deep on both sides, right child is a leaf.
    tree = build_tree([1, 2, 3, 4, 5, None, None, 6, None, None, 7])
    assert diameter_of_binary_tree(tree) == 4  # 6 -> 4 -> 2 -> 5 -> 7

    print("All tests passed.")
