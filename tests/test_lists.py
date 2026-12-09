
import pytest
from toolkit.lists import *


@pytest.mark.parametrize("words, expected", 
[
    (['banana', 'orange', 'Banana', 'Grapes'], ['banana', 'orange', 'grapes']),
    ([], []),
    (['a', 'b', 'c'], ['a', 'b', 'c']),        # already unique, unchanged
    (['a', 'a', 'a'], ['a']),                   # all duplicates
    (['c', 'a', 'b', 'a'], ['c', 'a', 'b']),   # order preserved, not sorted
])
def test_dedupe_items_removes_duplictes(words, expected):
    assert dedupe_items(words) == expected


@pytest.mark.parametrize("nested_list, expected", [
    ([[1,2],[3]], [1, 2, 3]),
    ([[1,2],[3], ['a', 'b']] , [1, 2, 3, 'a', 'b']),
    ([['c', 1, 'd'], [3, 5]], ['c', 1, 'd', 3, 5]),
    ([1, 2, 3], [1, 2, 3]),
    ([], []),                        # empty input
    ([[], []], []),                  # empty inner lists
    ([[1], [], [2]], [1, 2]),        # empty list in the middle
    (['ab', 'cd'], ['ab', 'cd']),    # strings stay whole, not split into chars
])
def test_flatten_nested_one_combined_list(nested_list, expected):
    assert flatten_nested(nested_list) == expected

@pytest.mark.parametrize("items, size, expected", [
    ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
    ([], 1, []),
    ([1, 2, 3, 4, 5, 6], 3, [[1, 2, 3], [4, 5, 6]]),
    ([1, 2], 4, [[1, 2]]),
    ([1, 2, 3], 1, [[1], [2], [3]]),
])
def test_chunk_returns_chunk_of_items(items, size, expected):
    assert chunk(items, size) == expected

@pytest.mark.parametrize("items, size", [
    ([1, 2], 0),
    ([1, 2], -1)

])
def test_chunk_with_zero_negative_size(items, size):
    with pytest.raises(ValueError, match="size must be positive"):
        chunk(items, size)