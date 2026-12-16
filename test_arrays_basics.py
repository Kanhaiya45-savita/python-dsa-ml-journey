import pytest

from dsa.arrays_basics import find_element, find_max


def test_find_element() -> None:
    assert find_element([10, 25, 40], 25) == 1
    assert find_element([10, 25, 40], 99) == -1


def test_find_max() -> None:
    assert find_max([10, 55, 25, 40]) == 55
    with pytest.raises(ValueError):
        find_max([])