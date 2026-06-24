# lehmer-code

[![CI](https://github.com/amaar-mc/lehmer-code/actions/workflows/ci.yml/badge.svg)](https://github.com/amaar-mc/lehmer-code/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

The Lehmer code and the factorial number system for ranking and unranking permutations, in
pure Python with zero dependencies: encode a permutation to its inversion vector and back,
convert integers to and from the factorial base, and map any permutation to its lexicographic
rank and any rank to its permutation.

## What is this?

A **permutation** of `range(n)` is a sequence of the integers `0, 1, ..., n - 1` with each
used exactly once. This library uses the 0-based convention everywhere.

The **Lehmer code** of a permutation `p` is the vector `L` where `L[i]` is the number of
positions `j > i` with `p[j] < p[i]`: the count of inversions that start at position `i`.
For a permutation of `range(n)` the code satisfies `0 <= L[i] <= n - 1 - i`, and the map from
permutations to codes is a bijection, so the permutation is recovered from its code by reading
each digit as "take the `L[i]`-th smallest of the values not yet used."

The **factorial number system** (also called factoradic) writes an integer as a sum of
multiples of factorials. With `digits` places written most-significant first, place `i` carries
the weight `(digits - 1 - i)!` and its digit ranges over `0 .. digits - 1 - i`. That digit
range is exactly the Lehmer code's range, which is the whole point: reading a Lehmer code as a
factoradic number gives the **lexicographic rank** of the permutation among all `n!`
permutations of `range(n)`, counted from `0`. Unranking inverts the chain: take the factoradic
digits of the rank, read them as a Lehmer code, and rebuild the permutation.

This library implements both directly, with no dependencies and strict typing.

## Install

```sh
pip install lehmer-code
```

## Quick start

```python
from lehmer_code import (
    to_lehmer, from_lehmer,
    to_factorial_base, from_factorial_base,
    rank_permutation, unrank_permutation,
    inversion_count,
)

# Lehmer code: L[i] counts later positions holding a smaller value
to_lehmer((0, 1, 2))   # [0, 0, 0]   (identity has no inversions)
to_lehmer((2, 1, 0))   # [2, 1, 0]   (reverse maxes out every place)
to_lehmer((2, 0, 3, 1))  # [2, 0, 1, 0]
from_lehmer([2, 0, 1, 0])  # (2, 0, 3, 1)

# Factorial number system: digit i (from the left) lies in 0 .. digits - 1 - i
to_factorial_base(5, digits=3)   # [2, 1, 0]   (5 = 2*2! + 1*1! + 0*0!)
to_factorial_base(0, digits=3)   # [0, 0, 0]
from_factorial_base([2, 1, 0])   # 5

# Lexicographic rank and its inverse
rank_permutation((2, 1, 0))            # 5   (the last of 3! = 6 permutations)
unrank_permutation(rank=5, size=3)     # (2, 1, 0)
unrank_permutation(rank=0, size=3)     # (0, 1, 2)

# Total inversions (equals the sum of the Lehmer code)
inversion_count((2, 1, 0))   # 3
```

## Command line

The package installs a `lehmer-code` command with `rank` and `unrank` subcommands:

```sh
lehmer-code rank 2 1 0     # 5
lehmer-code unrank 5 3     # 2 1 0
```

## API

Permutations are sequences of `0 .. n - 1`. Functions with more than one parameter are
keyword-only and have no defaults.

| Function | Description |
|---|---|
| `to_lehmer(permutation)` | The Lehmer code `L` where `L[i]` counts later positions with a smaller value |
| `from_lehmer(code)` | Rebuild the permutation of `range(n)` from a valid Lehmer code |
| `to_factorial_base(n, *, digits)` | The factoradic digits of `n`, most-significant first |
| `from_factorial_base(digits_vector)` | Decode a factoradic digit vector to its integer |
| `rank_permutation(permutation)` | The 0-based lexicographic rank among the `n!` permutations |
| `unrank_permutation(*, rank, size)` | The permutation of `range(size)` at a given rank |
| `inversion_count(permutation)` | The total inversions, equal to the sum of the Lehmer code |

Inputs are validated: a non-permutation (out-of-range values, repeats, or gaps), a Lehmer
digit larger than its place allows, a factoradic value that does not fit the requested number
of digits, a negative size, or a rank out of range for the size all raise a clear `ValueError`.

## Definitions

**Lehmer code.** For a permutation `p` of `range(n)`, `L[i]` is the number of `j > i` with
`p[j] < p[i]`. Each `L[i]` lies in `0 .. n - 1 - i`. The decode reads the code left to right,
treating `L[i]` as an index into the still-available values in increasing order, which inverts
the encode exactly.

**Factorial number system.** A mixed-radix positional system whose place values are
factorials. For `digits` places, most-significant first, place `i` has weight `(digits - 1 - i)!`
and digit range `0 .. digits - 1 - i`, so the rightmost digit is always `0`. Every integer in
`0 .. digits! - 1` has exactly one such representation.

**Rank and unrank.** The Lehmer code of a permutation, read as a factoradic number, is its
lexicographic rank among all `n!` permutations of `range(n)`, counted from `0`:
`rank_permutation` composes `to_lehmer` with `from_factorial_base`, and `unrank_permutation`
composes `to_factorial_base` with `from_lehmer`. Listing `unrank_permutation(rank=i, size=n)`
for `i` in `0 .. n! - 1` reproduces the permutations of `range(n)` in sorted order, so the rank
is exactly the position in that order.

## References

- Lehmer, D. H. (1960). Teaching combinatorial tricks to a computer. Proceedings of Symposia in Applied Mathematics, Volume 10.
- Knuth, D. E. (2011). The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1. Section 7.2.1.2.
- Laisant, C.-A. (1888). Sur la numeration factorielle, application aux permutations. Bulletin de la Societe Mathematique de France.

## License

MIT. Copyright (c) 2026 Amaar Chughtai.
