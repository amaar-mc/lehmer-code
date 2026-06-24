"""Tests for the factorial number system.

Coverage:
- Golden factoradic values verified by hand
- All-zero and all-max edge representations
- Round-trip conversion via exhaustive enumeration and Hypothesis
- The full sweep of 0 .. digits! - 1 maps onto distinct vectors in order
- Error handling for invalid inputs
"""

from __future__ import annotations

from math import factorial

import pytest
from hypothesis import given
from hypothesis import strategies as st

from lehmer_code import from_factorial_base, to_factorial_base

# ---------------------------------------------------------------------------
# Golden values
# ---------------------------------------------------------------------------


def test_golden_zero_is_all_zeros() -> None:
    assert to_factorial_base(0, digits=3) == [0, 0, 0]
    assert to_factorial_base(0, digits=5) == [0, 0, 0, 0, 0]


def test_golden_five_digits_3() -> None:
    # 5 = 2 * 2! + 1 * 1! + 0 * 0! = 4 + 1 + 0
    assert to_factorial_base(5, digits=3) == [2, 1, 0]


def test_golden_last_value_is_all_max() -> None:
    # digits! - 1 is the largest representable value; every place is at its max.
    assert to_factorial_base(factorial(3) - 1, digits=3) == [2, 1, 0]
    assert to_factorial_base(factorial(4) - 1, digits=4) == [3, 2, 1, 0]
    assert to_factorial_base(factorial(5) - 1, digits=5) == [4, 3, 2, 1, 0]


def test_golden_twentythree_digits_4() -> None:
    # 23 = 3 * 3! + 2 * 2! + 1 * 1! + 0 * 0! = 18 + 4 + 1 + 0 = 4! - 1
    assert to_factorial_base(23, digits=4) == [3, 2, 1, 0]
    assert from_factorial_base([3, 2, 1, 0]) == 23


def test_golden_from_factorial_base() -> None:
    assert from_factorial_base([2, 1, 0]) == 5
    assert from_factorial_base([0, 0, 0]) == 0
    assert from_factorial_base([1, 0, 0]) == 2


def test_rightmost_digit_is_always_zero() -> None:
    for digits in range(1, 8):
        for n in range(factorial(digits)):
            assert to_factorial_base(n, digits=digits)[-1] == 0


# ---------------------------------------------------------------------------
# Round-trip and sweep
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("digits", range(1, 8))
def test_round_trip_exhaustive(digits: int) -> None:
    for n in range(factorial(digits)):
        assert from_factorial_base(to_factorial_base(n, digits=digits)) == n


@pytest.mark.parametrize("digits", range(1, 8))
def test_sweep_is_a_bijection_onto_vectors(digits: int) -> None:
    vectors = [tuple(to_factorial_base(n, digits=digits)) for n in range(factorial(digits))]
    assert len(set(vectors)) == len(vectors)
    # The factoradic order is the integer order, so decoding back is the identity.
    assert [from_factorial_base(list(v)) for v in vectors] == list(range(factorial(digits)))


@given(data=st.data())
def test_round_trip_hypothesis(data: st.DataObject) -> None:
    digits = data.draw(st.integers(min_value=1, max_value=10))
    n = data.draw(st.integers(min_value=0, max_value=factorial(digits) - 1))
    vector = to_factorial_base(n, digits=digits)
    assert len(vector) == digits
    for place, digit in enumerate(vector):
        assert 0 <= digit <= digits - 1 - place
    assert from_factorial_base(vector) == n


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("digits", [0, -1, -5])
def test_to_factorial_base_bad_digits_raises(digits: int) -> None:
    with pytest.raises(ValueError, match="digits must be >= 1"):
        to_factorial_base(0, digits=digits)


def test_to_factorial_base_negative_n_raises() -> None:
    with pytest.raises(ValueError, match="n must be >= 0"):
        to_factorial_base(-1, digits=3)


def test_to_factorial_base_n_too_large_raises() -> None:
    # 3! == 6, so 6 is one past the end.
    with pytest.raises(ValueError, match="0 <= n < 3!"):
        to_factorial_base(6, digits=3)


def test_from_factorial_base_empty_raises() -> None:
    with pytest.raises(ValueError, match="must be non-empty"):
        from_factorial_base([])


def test_from_factorial_base_digit_too_large_raises() -> None:
    # Place 0 of a length-3 vector allows 0 .. 2.
    with pytest.raises(ValueError, match="place 0 must satisfy 0 <= digit <= 2"):
        from_factorial_base([3, 0, 0])


def test_from_factorial_base_digit_negative_raises() -> None:
    with pytest.raises(ValueError, match="place 1 must satisfy 0 <= digit <= 1"):
        from_factorial_base([0, -1, 0])
