import pytest

from tasks.src.exceptions import CollisionError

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
