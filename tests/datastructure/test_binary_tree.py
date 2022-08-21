from src.datastructures.binary_tree import (
    get_tree_max,
    get_tree_min,
    get_sorted_list_by_tree_node,
    delete_node,
)


def test_binary_tree__find_max_in_tree(tree_node_with_max_value):
    tree_node, max_value = tree_node_with_max_value
    assert get_tree_max(tree_node).value == max_value


def test_binary_tree__find_min_in_tree(tree_node_with_min_value):
    tree_node, min_value = tree_node_with_min_value
    assert get_tree_min(tree_node).value == min_value


def test_binary_tree__get_order_list(tree_node_with_sorted_list):
    tree_node, sorted_list = tree_node_with_sorted_list
    assert get_sorted_list_by_tree_node(tree_node) == sorted_list


def test_binary_tree_delete_node__no_left_node__pass(no_left_node_non_root):
    root = no_left_node_non_root.get_root()
    new_root_child = no_left_node_non_root.right

    assert root.left == no_left_node_non_root

    delete_node(no_left_node_non_root)

    assert root.left == new_root_child


def test_binary_tree_delete_node__no_right_node__pass(no_right_node_non_root):
    root = no_right_node_non_root.get_root()
    new_root_child = no_right_node_non_root.left

    assert root.right == no_right_node_non_root

    delete_node(no_right_node_non_root)

    assert root.right == new_root_child


def test_binary_tree__long_right_side__pass(all_childrens_node_long_right_non_root):
    node = all_childrens_node_long_right_non_root
    root = node.get_root()
    new_root_child = node.right

    assert root.right == node

    delete_node(node)

    assert root.right == new_root_child


def test_binary_tree_long_snake_right_side__pass(
    all_childrens_node_snake_right_non_root,
):
    node = all_childrens_node_snake_right_non_root
    root = node.get_root()
    new_root_child = node.right.left

    assert root.right == node

    delete_node(node)

    assert root.right == new_root_child


def test_binary_tree_long_left_children__pass(long_children_long_min_non_root):
    node = long_children_long_min_non_root
    root = node.get_root()
    new_root_child = node.right.left.left

    assert root.right == node

    delete_node(node)

    assert root.right == new_root_child
