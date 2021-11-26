import pytest

from tasks.src.exceptions import CollisionError
from tasks.src.datastructures.binary_tree import (
    get_tree_max,
    get_tree_min,
    insert_value_to_tree,
    get_sorted_list_by_tree_node,
    delete_node,
)

SOME_KEY = 123


def test_simple_hash_table__insert_value__get_value_by_key(simple_hash_table):
    value = 1234567
    simple_hash_table.insert(SOME_KEY, value)

    assert simple_hash_table.get(SOME_KEY) == value


def test_simple_hash_table__delete_and_get_without_key__raise_keyerror(
    simple_hash_table,
):
    with pytest.raises(KeyError):
        simple_hash_table.delete(SOME_KEY)

    with pytest.raises(KeyError):
        simple_hash_table.get(SOME_KEY)


def test_simple_hash_table__has_collision__raise_error(simple_hash_table):
    simple_hash_table.insert(SOME_KEY, 123)
    with pytest.raises(CollisionError):
        simple_hash_table.insert(SOME_KEY + simple_hash_table.table_size, 123)


def test_simple_hash_table__delete_value__get_value_raise_error(simple_hash_table):
    simple_hash_table.insert(SOME_KEY, 123)
    simple_hash_table.delete(SOME_KEY)
    with pytest.raises(KeyError):
        simple_hash_table.get(SOME_KEY)


def test_no_collision_simple_hash_table__insert_value__get_value_by_key(
    no_collision_simple_hash_table,
):
    value = 1234567
    no_collision_simple_hash_table.insert(SOME_KEY, value)

    assert no_collision_simple_hash_table.get(SOME_KEY) == value


def test_no_collision_simple_hash_table__delete_and_get_without_key__raise_keyerror(
    no_collision_simple_hash_table,
):
    with pytest.raises(KeyError):
        no_collision_simple_hash_table.delete(SOME_KEY)

    with pytest.raises(KeyError):
        no_collision_simple_hash_table.get(SOME_KEY)


def test_no_collision_simple_hash_table__delete_value__get_value_raise_error(
    no_collision_simple_hash_table,
):
    no_collision_simple_hash_table.insert(SOME_KEY, 123)
    no_collision_simple_hash_table.delete(SOME_KEY)
    with pytest.raises(KeyError):
        no_collision_simple_hash_table.get(SOME_KEY)


def test_no_collision_simple_hash_table__has_collision__pass(
    no_collision_simple_hash_table,
):
    """
    correct implementation of this test is to mock hash method and return same hash
    instead of knowing some internal implementation
    """
    key_value_paris = [
        (SOME_KEY, 1),
        (SOME_KEY + no_collision_simple_hash_table.table_size, 2),
    ]
    for key, value in key_value_paris:
        no_collision_simple_hash_table.insert(key, value)

    assert [
        (key, no_collision_simple_hash_table.get(key)) for key, _ in key_value_paris
    ] == key_value_paris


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
