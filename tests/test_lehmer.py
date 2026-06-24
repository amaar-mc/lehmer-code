"""Tests for the Lehmer code and permutation rank/unrank.

Coverage:
- Golden Lehmer codes from the project requirements, plus a hand-checked 4- and
  5-element example
- Exhaustive round-trips over all permutations of range(n) for n up to 7
- Lexicographic consistency: rank really is the position in sorted order
- inversion_count equals the sum of the Lehmer code
- Error handling for invalid inputs
"""

from __future__ import annotations

from itertools import permutations
from math import factorial

import pytest
from hypothesis import given
from hypothesis import strategies as st

from lehmer_code import (
    from_lehmer,
    inversion_count,
    rank_permutation,
    to_lehmer,
    unrank_permutation,
)

# ---------------------------------------------------------------------------
# Golden Lehmer codes
# ---------------------------------------------------------------------------


def test_golden_identity() -> None:
    assert to_lehmer((0, 1, 2)) == [0, 0, 0]


def test_golden_reverse() -> None:
    assert to_lehmer((2, 1, 0)) == [2, 1, 0]


def test_golden_swap_first_two() -> None:
    assert to_lehmer((1, 0, 2)) == [1, 0, 0]


def test_golden_hand_checked_four_elements() -> None:
    # p = (2, 0, 3, 1)
    # i=0 (value 2): later values < 2 are 0 and 1 -> 2
    # i=1 (value 0): later values < 0 -> 0
    # i=2 (value 3): later values < 3 is 1 -> 1
    # i=3 (value 1): none after -> 0
    assert to_lehmer((2, 0, 3, 1)) == [2, 0, 1, 0]


def test_golden_hand_checked_five_elements() -> None:
    # p = (3, 1, 4, 0, 2)
    # i=0 (value 3): later values < 3 are 1, 0, 2 -> 3
    # i=1 (value 1): later values < 1 is 0 -> 1
    # i=2 (value 4): later values < 4 are 0, 2 -> 2
    # i=3 (value 0): none later < 0 -> 0
    # i=4 (value 2): none after -> 0
    assert to_lehmer((3, 1, 4, 0, 2)) == [3, 1, 2, 0, 0]


def test_golden_from_lehmer() -> None:
    assert from_lehmer([0, 0, 0]) == (0, 1, 2)
    assert from_lehmer([2, 1, 0]) == (2, 1, 0)
    assert from_lehmer([1, 0, 0]) == (1, 0, 2)
    assert from_lehmer([2, 0, 1, 0]) == (2, 0, 3, 1)


def test_lehmer_digit_ranges() -> None:
    for n in range(0, 7):
        for perm in permutations(range(n)):
            code = to_lehmer(perm)
            for i, digit in enumerate(code):
                assert 0 <= digit <= n - 1 - i


# ---------------------------------------------------------------------------
# Exhaustive round-trips
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("n", range(0, 8))
def test_from_lehmer_inverts_to_lehmer(n: int) -> None:
    for perm in permutations(range(n)):
        assert from_lehmer(to_lehmer(perm)) == perm


@pytest.mark.parametrize("n", range(0, 8))
def test_rank_unrank_is_identity(n: int) -> None:
    for i in range(factorial(n)):
        assert rank_permutation(unrank_permutation(rank=i, size=n)) == i


@pytest.mark.parametrize("n", range(0, 8))
def test_unrank_of_rank_is_identity(n: int) -> None:
    for perm in permutations(range(n)):
        assert unrank_permutation(rank=rank_permutation(perm), size=n) == perm


# ---------------------------------------------------------------------------
# Lexicographic consistency
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("n", range(0, 7))
def test_rank_is_lexicographic_position(n: int) -> None:
    ordered = sorted(permutations(range(n)))
    for index, perm in enumerate(ordered):
        assert rank_permutation(perm) == index


@pytest.mark.parametrize("n", range(0, 7))
def test_unrank_matches_sorted_permutations(n: int) -> None:
    ordered = sorted(permutations(range(n)))
    for index in range(factorial(n)):
        assert unrank_permutation(rank=index, size=n) == ordered[index]


def test_last_permutation_has_max_rank() -> None:
    for n in range(1, 8):
        last = tuple(range(n - 1, -1, -1))
        assert rank_permutation(last) == factorial(n) - 1


@given(data=st.data())
def test_rank_unrank_property(data: st.DataObject) -> None:
    n = data.draw(st.integers(min_value=0, max_value=8))
    rank = data.draw(st.integers(min_value=0, max_value=factorial(n) - 1))
    perm = unrank_permutation(rank=rank, size=n)
    assert sorted(perm) == list(range(n))
    assert rank_permutation(perm) == rank


# ---------------------------------------------------------------------------
# inversion_count
# ---------------------------------------------------------------------------


def test_golden_inversion_count() -> None:
    assert inversion_count((0, 1, 2)) == 0
    assert inversion_count((2, 1, 0)) == 3
    assert inversion_count((1, 0, 2)) == 1


@pytest.mark.parametrize("n", range(0, 8))
def test_inversion_count_equals_lehmer_sum(n: int) -> None:
    for perm in permutations(range(n)):
        assert inversion_count(perm) == sum(to_lehmer(perm))


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------


def test_to_lehmer_rejects_repeats() -> None:
    with pytest.raises(ValueError, match="is repeated"):
        to_lehmer((0, 0, 1))


def test_to_lehmer_rejects_out_of_range() -> None:
    with pytest.raises(ValueError, match="out of range"):
        to_lehmer((0, 1, 3))


def test_to_lehmer_rejects_gaps() -> None:
    # (0, 2) has length 2 so range is 0 .. 1; the value 2 is out of range.
    with pytest.raises(ValueError, match="out of range"):
        to_lehmer((0, 2))


def test_to_lehmer_rejects_negative() -> None:
    with pytest.raises(ValueError, match="out of range"):
        to_lehmer((-1, 0))


def test_inversion_count_rejects_non_permutation() -> None:
    with pytest.raises(ValueError, match="is repeated"):
        inversion_count((1, 1))


def test_rank_permutation_rejects_non_permutation() -> None:
    with pytest.raises(ValueError, match="out of range"):
        rank_permutation((0, 5, 1))


def test_from_lehmer_rejects_digit_too_large() -> None:
    # Position 0 of a length-3 code allows 0 .. 2.
    with pytest.raises(ValueError, match="position 0 must satisfy 0 <= digit <= 2"):
        from_lehmer([3, 0, 0])


def test_from_lehmer_rejects_last_digit_nonzero() -> None:
    # Position 2 of a length-3 code allows only 0.
    with pytest.raises(ValueError, match="position 2 must satisfy 0 <= digit <= 0"):
        from_lehmer([0, 0, 1])


def test_unrank_negative_size_raises() -> None:
    with pytest.raises(ValueError, match="size must be >= 0"):
        unrank_permutation(rank=0, size=-1)


def test_unrank_rank_too_large_raises() -> None:
    # 3! == 6, so 6 is one past the end.
    with pytest.raises(ValueError, match="0 <= rank < 3!"):
        unrank_permutation(rank=6, size=3)


def test_unrank_rank_negative_raises() -> None:
    with pytest.raises(ValueError, match="0 <= rank < 3!"):
        unrank_permutation(rank=-1, size=3)


def test_empty_permutation_round_trips() -> None:
    assert to_lehmer(()) == []
    assert from_lehmer([]) == ()
    assert rank_permutation(()) == 0
    assert unrank_permutation(rank=0, size=0) == ()
    assert inversion_count(()) == 0
