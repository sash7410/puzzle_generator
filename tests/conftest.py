"""
Pytest fixtures for anagram puzzle tests.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from anagram_puzzle import AnagramPuzzle  # pylint: disable=wrong-import-position


@pytest.fixture
def small_words():
    """Small word list for fast tests."""
    return [
        "CAT", "ACT", "TAC",
        "DOG", "GOD",
        "STOP", "POTS", "TOPS", "SPOT",
        "APPLE",
        "LISTEN", "SILENT", "ENLIST",
        "ABCDEFGHI",
    ]


@pytest.fixture
def puzzle_with_small_dict(small_words):  # pylint: disable=redefined-outer-name
    """AnagramPuzzle loaded with small test word list."""
    puzzle = AnagramPuzzle(auto_load=False)
    puzzle._load_from_words(small_words)  # pylint: disable=protected-access
    return puzzle


@pytest.fixture
def full_puzzle():
    """AnagramPuzzle with full sowpods word list."""
    wordlist_path = Path(__file__).parent.parent / "sowpods.txt"
    if not wordlist_path.exists():
        pytest.skip("sowpods.txt not found")
    return AnagramPuzzle(wordlist_path=wordlist_path)
