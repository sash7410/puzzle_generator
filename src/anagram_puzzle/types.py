"""
Shared types and exceptions for the anagram puzzle library.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional


class Difficulty(Enum):
    """Difficulty levels based on word length."""

    EASY = "easy"        # 2-4 letters
    MEDIUM = "medium"    # 5-6 letters
    HARD = "hard"        # 7-8 letters
    EXPERT = "expert"    # 9-12 letters


@dataclass(frozen=True)
class Puzzle:
    """Represents a single puzzle."""

    scrambled: str
    is_solvable: bool
    difficulty: Optional[Difficulty]
    _solution_key: str


@dataclass(frozen=True)
class PuzzleResult:
    """Result after checking an answer."""

    is_correct: bool
    submitted_answer: str
    all_valid_solutions: List[str]


class AnagramPuzzleError(Exception):
    """Base error for this library."""


class WordListNotLoadedError(AnagramPuzzleError):
    """Tried to do something before loading the word list."""


class WordListNotFoundError(AnagramPuzzleError):
    """Could not find the word list file."""


class InvalidLengthError(AnagramPuzzleError):
    """No words of that length in the word list."""


class UnsolvablePuzzleGenerationError(AnagramPuzzleError):
    """Could not generate an unsolvable puzzle."""
