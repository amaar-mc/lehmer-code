"""Lehmer codes, the factorial number system, and permutation rank/unrank."""

from __future__ import annotations

from itertools import permutations
from math import factorial

from lehmer_code import (
    from_factorial_base,
    from_lehmer,
    inversion_count,
    rank_permutation,
    to_factorial_base,
    to_lehmer,
    unrank_permutation,
)


def show_lehmer(permutation: tuple[int, ...]) -> None:
    code = to_lehmer(permutation)
    print(f"permutation {permutation}")
    print(f"  Lehmer code     {code}")
    print(f"  inversions      {inversion_count(permutation)} (= sum of code {sum(code)})")
    print(f"  rebuilt         {from_lehmer(code)}")
    print(f"  lexicographic rank {rank_permutation(permutation)}")
    print()


def show_factorial(n: int, digits: int) -> None:
    vector = to_factorial_base(n, digits=digits)
    print(f"{n} in factorial base with {digits} digits: {vector}")
    print(f"  decodes back to {from_factorial_base(vector)}")
    print()


def show_lexicographic_order(size: int) -> None:
    print(f"all permutations of range({size}) in lexicographic order:")
    for rank in range(factorial(size)):
        permutation = unrank_permutation(rank=rank, size=size)
        assert rank_permutation(permutation) == rank
        print(f"  rank {rank}: {permutation}")
    in_order = list(permutations(range(size))) == sorted(permutations(range(size)))
    print(f"  unrank order matches sorted(permutations): {in_order}")
    print()


def main() -> None:
    show_lehmer((2, 0, 3, 1))
    show_lehmer((2, 1, 0))
    show_factorial(5, 3)
    show_factorial(factorial(4) - 1, 4)
    show_lexicographic_order(3)


if __name__ == "__main__":
    main()
