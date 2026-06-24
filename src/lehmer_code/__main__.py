"""Command-line interface for the lehmer-code package.

Two subcommands:

``rank PERMUTATION``
    Print the 0-based lexicographic rank of a permutation of ``range(n)``,
    given as space-separated integers (for example ``2 1 0``).

``unrank RANK SIZE``
    Print the permutation of ``range(size)`` at the given 0-based rank, as
    space-separated integers.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from lehmer_code.lehmer import rank_permutation, unrank_permutation


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lehmer-code",
        description="Rank a permutation of range(n) or unrank an index for a given size.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    rank_parser = subparsers.add_parser(
        "rank",
        help="print the 0-based lexicographic rank of a permutation of range(n)",
    )
    rank_parser.add_argument(
        "permutation",
        type=int,
        nargs="+",
        help="the permutation as space-separated integers, a permutation of range(n)",
    )

    unrank_parser = subparsers.add_parser(
        "unrank",
        help="print the permutation of range(size) at a given 0-based rank",
    )
    unrank_parser.add_argument("rank", type=int, help="the 0-based lexicographic rank")
    unrank_parser.add_argument("size", type=int, help="the size n of the permutation")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI. Returns a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "rank":
        print(rank_permutation(args.permutation))
    elif args.command == "unrank":
        permutation = unrank_permutation(rank=args.rank, size=args.size)
        print(" ".join(str(value) for value in permutation))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
