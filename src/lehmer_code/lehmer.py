"""The Lehmer code of a permutation and its lexicographic rank and unrank.

A permutation here is a sequence of the integers ``0 .. n - 1``, each used once
(a permutation of ``range(n)``). The 0-based convention is used throughout.

The **Lehmer code** of a permutation ``p`` is the vector ``L`` where ``L[i]`` is
the number of positions ``j > i`` with ``p[j] < p[i]``: the count of inversions
that start at position ``i``. For a permutation of ``range(n)`` the code
satisfies ``0 <= L[i] <= n - 1 - i``, which is exactly the digit range of the
factorial number system. The map from permutations to Lehmer codes is a
bijection, so a permutation is recovered from its code.

Reading the Lehmer code as a factoradic number gives the **lexicographic rank**
of the permutation among all ``n!`` permutations of ``range(n)``, counted from
``0``. Unranking inverts this: the permutation at a given rank is the one whose
Lehmer code is the factoradic representation of that rank.

All functions are pure and reject invalid input with a clear ValueError.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import factorial

from lehmer_code.factorial import from_factorial_base, to_factorial_base


def _check_permutation(permutation: Sequence[int]) -> tuple[int, ...]:
    """Validate that ``permutation`` is a permutation of ``range(n)`` and return it."""
    perm = tuple(permutation)
    n = len(perm)
    seen = [False] * n
    for value in perm:
        if value < 0 or value >= n:
            raise ValueError(
                f"expected a permutation of range({n}); value {value} is out of range 0 .. {n - 1}"
            )
        if seen[value]:
            raise ValueError(f"expected a permutation of range({n}); value {value} is repeated")
        seen[value] = True
    return perm


def to_lehmer(permutation: Sequence[int]) -> list[int]:
    """Return the Lehmer code of a permutation of ``range(n)``.

    ``L[i]`` counts the positions ``j > i`` with ``permutation[j] <
    permutation[i]`` (the inversions starting at ``i``). The result has the same
    length ``n`` as the permutation and satisfies ``0 <= L[i] <= n - 1 - i``.

    Parameters
    ----------
    permutation:
        A permutation of ``range(n)``: a sequence containing each of
        ``0 .. n - 1`` exactly once.

    Returns
    -------
    list[int]
        The Lehmer code of the permutation.

    Raises
    ------
    ValueError
        If the input is not a permutation of ``range(n)`` (out-of-range values,
        repeats, or gaps).

    Examples
    --------
    >>> to_lehmer((0, 1, 2))
    [0, 0, 0]
    >>> to_lehmer((2, 1, 0))
    [2, 1, 0]
    >>> to_lehmer((1, 0, 2))
    [1, 0, 0]
    """
    perm = _check_permutation(permutation)
    n = len(perm)
    return [sum(1 for j in range(i + 1, n) if perm[j] < perm[i]) for i in range(n)]


def from_lehmer(code: Sequence[int]) -> tuple[int, ...]:
    """Return the permutation reconstructed from a Lehmer code.

    The inverse of :func:`to_lehmer`. For a length-``n`` code, ``code[i]`` must
    satisfy ``0 <= code[i] <= n - 1 - i``; it selects the ``code[i]``-th smallest
    of the values not yet used, which rebuilds the permutation of ``range(n)``.

    Parameters
    ----------
    code:
        A valid Lehmer code: a sequence whose entry ``code[i]`` lies in
        ``0 .. n - 1 - i`` where ``n`` is the length.

    Returns
    -------
    tuple[int, ...]
        The permutation of ``range(n)`` whose Lehmer code is ``code``.

    Raises
    ------
    ValueError
        If any entry is out of its allowed range ``0 .. n - 1 - i``.

    Examples
    --------
    >>> from_lehmer([0, 0, 0])
    (0, 1, 2)
    >>> from_lehmer([2, 1, 0])
    (2, 1, 0)
    >>> from_lehmer([1, 0, 0])
    (1, 0, 2)
    """
    digits = list(code)
    n = len(digits)
    available = list(range(n))
    out: list[int] = []
    for i, digit in enumerate(digits):
        upper = n - 1 - i
        if digit < 0 or digit > upper:
            raise ValueError(
                f"Lehmer digit at position {i} must satisfy 0 <= digit <= {upper}, got {digit}"
            )
        out.append(available.pop(digit))
    return tuple(out)


def inversion_count(permutation: Sequence[int]) -> int:
    """Return the total number of inversions of a permutation of ``range(n)``.

    An inversion is a pair of positions ``i < j`` with ``permutation[i] >
    permutation[j]``. This equals the sum of the Lehmer code, and is computed
    directly here.

    Parameters
    ----------
    permutation:
        A permutation of ``range(n)``.

    Returns
    -------
    int
        The number of inversions, in ``0 .. n * (n - 1) // 2``.

    Raises
    ------
    ValueError
        If the input is not a permutation of ``range(n)``.

    Examples
    --------
    >>> inversion_count((0, 1, 2))
    0
    >>> inversion_count((2, 1, 0))
    3
    """
    perm = _check_permutation(permutation)
    n = len(perm)
    return sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])


def rank_permutation(permutation: Sequence[int]) -> int:
    """Return the 0-based lexicographic rank of a permutation of ``range(n)``.

    The rank is the position of the permutation among all ``n!`` permutations of
    ``range(n)`` listed in lexicographic order, counted from ``0``. It is the
    Lehmer code of the permutation read as a factorial-number-system value.

    Parameters
    ----------
    permutation:
        A permutation of ``range(n)``. The empty permutation has rank ``0``.

    Returns
    -------
    int
        The lexicographic rank, in ``0 .. n! - 1``.

    Raises
    ------
    ValueError
        If the input is not a permutation of ``range(n)``.

    Examples
    --------
    >>> rank_permutation((0, 1, 2))
    0
    >>> rank_permutation((2, 1, 0))
    5
    """
    perm = _check_permutation(permutation)
    if len(perm) == 0:
        return 0
    return from_factorial_base(to_lehmer(perm))


def unrank_permutation(*, rank: int, size: int) -> tuple[int, ...]:
    """Return the permutation of ``range(size)`` at a given lexicographic rank.

    The inverse of :func:`rank_permutation`. The permutation is the one whose
    Lehmer code is the factoradic representation of ``rank``, so listing
    ``unrank_permutation(rank=i, size=size)`` for ``i`` in ``0 .. size! - 1``
    reproduces the permutations of ``range(size)`` in lexicographic order.

    Parameters
    ----------
    rank:
        The 0-based lexicographic rank. Must satisfy ``0 <= rank < size!``.
    size:
        The size ``n`` of the permutation. Must be >= 0; size ``0`` yields the
        empty permutation at rank ``0``.

    Returns
    -------
    tuple[int, ...]
        The permutation of ``range(size)`` at lexicographic position ``rank``.

    Raises
    ------
    ValueError
        If ``size < 0`` or ``rank`` is out of range ``0 .. size! - 1``.

    Examples
    --------
    >>> unrank_permutation(rank=0, size=3)
    (0, 1, 2)
    >>> unrank_permutation(rank=5, size=3)
    (2, 1, 0)
    """
    if size < 0:
        raise ValueError(f"size must be >= 0, got {size}")
    limit = factorial(size)
    if rank < 0 or rank >= limit:
        raise ValueError(f"rank must satisfy 0 <= rank < {size}! = {limit}, got {rank}")
    if size == 0:
        return ()
    return from_lehmer(to_factorial_base(rank, digits=size))
