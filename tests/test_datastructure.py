import pytest

from tasks.src.exceptions import CollisionError

SOME_KEY = 123


def test__simple_hash_table_insert_value__get_value_by_key(simple_hash_table):
    value = 1234567
    simple_hash_table.insert(SOME_KEY, value)

    assert simple_hash_table.get(SOME_KEY) == value


def test__delete_and_get_without_key__raise_keyerror(simple_hash_table):
    with pytest.raises(KeyError):
        simple_hash_table.delete(SOME_KEY)

    with pytest.raises(KeyError):
        simple_hash_table.get(SOME_KEY)


def test__simple_hash_table_has_collision__raise_error(simple_hash_table):
    simple_hash_table.insert(SOME_KEY, 123)
    with pytest.raises(CollisionError):
        simple_hash_table.insert(SOME_KEY + simple_hash_table.table_size, 123)


def test_delete_value__get_value_raise_error(simple_hash_table):
    simple_hash_table.insert(SOME_KEY, 123)
    simple_hash_table.delete(SOME_KEY)
    with pytest.raises(KeyError):
        simple_hash_table.get(SOME_KEY)
