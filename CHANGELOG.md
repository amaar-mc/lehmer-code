# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-23

### Added
- `to_lehmer(permutation)` and `from_lehmer(code)`: the Lehmer code of a
  permutation of `range(n)` (the inversion-count vector `L[i]`) and its inverse
  that rebuilds the permutation from a valid code.
- `to_factorial_base(n, *, digits)` and `from_factorial_base(digits_vector)`:
  the factorial number system (factoradic) representation of an integer in a
  fixed number of digits, most-significant first, and its inverse.
- `rank_permutation(permutation)` and `unrank_permutation(*, rank, size)`: the
  0-based lexicographic rank of a permutation among all `n!` permutations of
  `range(n)`, via its Lehmer code read in the factorial base, and the inverse.
- `inversion_count(permutation)`: the total number of inversions, equal to the
  sum of the Lehmer code.
- `lehmer-code` command-line interface that ranks a permutation of `range(n)`
  and unranks an index for a given size.
