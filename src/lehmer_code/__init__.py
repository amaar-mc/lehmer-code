"""The Lehmer code and the factorial number system in pure Python.

A permutation is a sequence of the integers ``0 .. n - 1``, each used once (a
permutation of ``range(n)``); the 0-based convention is used throughout. The
**Lehmer code** of a permutation ``p`` is the inversion-count vector ``L`` where
``L[i]`` counts the positions ``j > i`` with ``p[j] < p[i]``, satisfying
``0 <= L[i] <= n - 1 - i``. Read as a **factorial-number-system** value, the
Lehmer code is the lexicographic rank of the permutation among all ``n!``
permutations of ``range(n)``, so ranking and unranking permutations reduce to
converting to and from the factorial base.

Example:
    >>> from lehmer_code import to_lehmer, rank_permutation, unrank_permutation
    >>> to_lehmer((2, 0, 1))
    [2, 0, 0]
    >>> rank_permutation((2, 1, 0))
    5
    >>> unrank_permutation(rank=5, size=3)
    (2, 1, 0)
"""

from lehmer_code.factorial import from_factorial_base, to_factorial_base
from lehmer_code.lehmer import (
    from_lehmer,
    inversion_count,
    rank_permutation,
    to_lehmer,
    unrank_permutation,
)

__all__ = [
    "from_factorial_base",
    "from_lehmer",
    "inversion_count",
    "rank_permutation",
    "to_factorial_base",
    "to_lehmer",
    "unrank_permutation",
]
__version__ = "0.1.0"
