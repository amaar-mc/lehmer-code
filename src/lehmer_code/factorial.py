"""The factorial number system (the factoradic representation).

The factorial number system writes a non-negative integer as a sum of multiples
of factorials. With ``digits`` places and digits written most-significant first,
place ``i`` (counting from the left, ``0``-based) carries the weight
``(digits - 1 - i)!`` and its digit ranges over ``0 .. digits - 1 - i``. Reading
from the right with a ``1``-based index ``k``, the ``k``-th digit lies in
``0 .. k`` and carries weight ``k!``. The rightmost digit therefore always lies
in ``0 .. 0`` and is always zero.

Every integer in ``0 .. digits! - 1`` has exactly one such representation, so the
system is a positional numeral system with mixed (factorial) radices. It is the
exact value system that the Lehmer code of a permutation is read in, which is why
ranking and unranking permutations reduces to converting to and from this base.

All functions are pure and reject invalid input with a clear ValueError.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import factorial


def to_factorial_base(n: int, *, digits: int) -> list[int]:
    """Return the factorial-number-system digits of ``n``, most-significant first.

    The result has length ``digits``. Place ``i`` (``0``-based from the left)
    holds a digit in ``0 .. digits - 1 - i`` with weight ``(digits - 1 - i)!``,
    so the rightmost digit is always ``0``. The representation is unique and
    inverts :func:`from_factorial_base`.

    Parameters
    ----------
    n:
        Non-negative integer to convert. Must satisfy ``0 <= n < digits!``.
    digits:
        Number of factorial places to use. Must be >= 1.

    Returns
    -------
    list[int]
        The ``digits`` factoradic digits, most-significant first.

    Raises
    ------
    ValueError
        If ``digits < 1``, ``n`` is negative, or ``n`` does not fit in
        ``digits`` factorial places (that is ``n >= digits!``).

    Examples
    --------
    >>> to_factorial_base(0, digits=3)
    [0, 0, 0]
    >>> to_factorial_base(5, digits=3)
    [2, 1, 0]
    >>> to_factorial_base(23, digits=4)
    [3, 2, 1, 0]
    """
    if digits < 1:
        raise ValueError(f"digits must be >= 1, got {digits}")
    if n < 0:
        raise ValueError(f"n must be >= 0, got {n}")
    limit = factorial(digits)
    if n >= limit:
        raise ValueError(f"n must satisfy 0 <= n < {digits}! = {limit}, got {n}")
    out: list[int] = []
    remainder = n
    for place in range(digits):
        radix = digits - place
        weight = factorial(radix - 1)
        out.append(remainder // weight)
        remainder %= weight
    return out


def from_factorial_base(digits_vector: Sequence[int]) -> int:
    """Return the integer encoded by a factorial-number-system digit vector.

    The inverse of :func:`to_factorial_base`. The vector is most-significant
    first; for a length-``d`` vector, place ``i`` (``0``-based from the left)
    must hold a digit in ``0 .. d - 1 - i`` and contributes
    ``digit * (d - 1 - i)!``.

    Parameters
    ----------
    digits_vector:
        The factoradic digits, most-significant first. Must be non-empty and
        each digit must be within its place range.

    Returns
    -------
    int
        The integer in ``0 .. len(digits_vector)! - 1`` that the vector encodes.

    Raises
    ------
    ValueError
        If the vector is empty or any digit is out of its place range.

    Examples
    --------
    >>> from_factorial_base([2, 1, 0])
    5
    >>> from_factorial_base([0, 0, 0])
    0
    >>> from_factorial_base([3, 2, 1, 0])
    23
    """
    vector = list(digits_vector)
    length = len(vector)
    if length < 1:
        raise ValueError("digits_vector must be non-empty")
    total = 0
    for place, digit in enumerate(vector):
        radix = length - place
        upper = radix - 1
        if digit < 0 or digit > upper:
            raise ValueError(
                f"factoradic digit at place {place} must satisfy 0 <= digit <= {upper}, got {digit}"
            )
        total += digit * factorial(upper)
    return total
