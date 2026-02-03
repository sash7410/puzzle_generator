"""
Anagram Puzzle Library - generate and verify anagram puzzles
"""

from .types import (
    AnagramPuzzleError,
    Difficulty,
    InvalidLengthError,
    Puzzle,
    PuzzleResult,
    UnsolvablePuzzleGenerationError,
    WordListNotFoundError,
    WordListNotLoadedError,
)

from .puzzle import AnagramPuzzle

__version__ = "1.0.0"

__all__ = [
    "AnagramPuzzle",
    "Puzzle",
    "PuzzleResult",
    "Difficulty",
    "AnagramPuzzleError",
    "WordListNotLoadedError",
    "WordListNotFoundError",
    "InvalidLengthError",
    "UnsolvablePuzzleGenerationError",
]
