"""Tests for the lehmer-code command-line interface."""

from __future__ import annotations

import pytest

from lehmer_code.__main__ import main


def test_cli_rank(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["rank", "2", "1", "0"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "5"


def test_cli_rank_identity(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["rank", "0", "1", "2"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "0"


def test_cli_unrank(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["unrank", "5", "3"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "2 1 0"


def test_cli_unrank_identity(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["unrank", "0", "3"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "0 1 2"


def test_cli_round_trip(capsys: pytest.CaptureFixture[str]) -> None:
    main(["unrank", "13", "4"])
    permutation = capsys.readouterr().out.strip()
    main(["rank", *permutation.split()])
    assert capsys.readouterr().out.strip() == "13"


def test_cli_rank_rejects_non_permutation() -> None:
    with pytest.raises(ValueError, match="out of range"):
        main(["rank", "0", "5", "1"])


def test_cli_unrank_rejects_bad_rank() -> None:
    with pytest.raises(ValueError, match="0 <= rank < 3!"):
        main(["unrank", "6", "3"])
