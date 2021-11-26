from typing import Sequence, Optional
from tasks.src.entities import BinaryTreeNode


def get_tree_min(tree_node: BinaryTreeNode) -> BinaryTreeNode:
    while tree_node.left is not None:
        tree_node = tree_node.left
    return tree_node


def get_tree_max(tree_node: BinaryTreeNode) -> BinaryTreeNode:
    while tree_node.right is not None:
        tree_node = tree_node.right
    return tree_node


def insert_value_to_tree(tree_node: BinaryTreeNode, value):
    insert_node = BinaryTreeNode(value=value)
    search_node = tree_node.get_root()

    while search_node is not None:
        parent_node = search_node
        search_node = (
            search_node.left
            if insert_node.value < search_node.value
            else search_node.right
        )

    insert_node.parent = parent_node

    if insert_node.value < parent_node.value:
        parent_node.left = insert_node
    else:
        parent_node.right = insert_node


def create_tree_from_seq(values: Sequence[int]):
    root = BinaryTreeNode(value=values[0])

    for value in values[1:]:
        insert_value_to_tree(root, value)
    return root


def get_sorted_list_by_tree_node(node: BinaryTreeNode):
    if node is None:
        return []

    left_side = get_sorted_list_by_tree_node(node.left)
    right_side = get_sorted_list_by_tree_node(node.right)
    return [*left_side, node.value, *right_side]


def transplant(parent: BinaryTreeNode, child: Optional[BinaryTreeNode]):
    if parent.is_root():
        parent.set_root(child)

    if parent == parent.parent.left:
        parent.parent.left = child
    else:
        parent.parent.right = child

    if child is not None:
        child.parent = parent.parent


def delete_node(node: BinaryTreeNode):
    if node.left is None:
        transplant(node, node.right)
        return

    if node.right is None:
        transplant(node, node.left)
        return

    replacement = get_tree_min(node.right)
    if replacement.parent != node:
        transplant(replacement, replacement.right)
        replacement.right = node.right
        replacement.right.parent = replacement
    transplant(node, replacement)
    replacement.left = node.left
    replacement.left.parent = replacement
