"""
Main AnagramPuzzle class.
"""

import random
from pathlib import Path
from typing import Dict, List, Optional, Union

from .types import (
    Difficulty,
    InvalidLengthError,
    Puzzle,
    PuzzleResult,
    UnsolvablePuzzleGenerationError,
    WordListNotFoundError,
    WordListNotLoadedError,
)
from .utils import get_non_anagram_word, shuffle_word

# difficulty -> (min_length, max_length)
DIFFICULTY_LENGTH_RANGES = {
    Difficulty.EASY: (2, 4),
    Difficulty.MEDIUM: (5, 6),
    Difficulty.HARD: (7, 8),
    Difficulty.EXPERT: (9, 12),
}
DEFAULT_WORDLIST_FILENAME = "sowpods.txt"
MIN_WORD_LENGTH = 2


class AnagramPuzzle:
    """
    Main class for generating and verifying anagram puzzles.

    Example:
        game = AnagramPuzzle()
        puzzle = game.generate(5)
        result = game.verify(puzzle, 'APPLE')
    """

    def __init__(
        self,
        wordlist_path: Optional[Union[str, Path]] = None,
        *,
        auto_load: bool = True,
    ) -> None:
        """
        Initialize the puzzle generator.

        Args:
            wordlist_path: Path to word list file. If None, searches common locations.
            auto_load: If True, loads word list right away. If False, call load() yourself.
        """
        self._wordlist_path = Path(wordlist_path) if wordlist_path else None
        # map between the sorted word key and the possible anagrams in the word list
        self._anagram_map: Dict[str, List[str]] = {}
        # map between the length of the word and all the word keys of that length
        self._length_map: Dict[int, List[str]] = {}
        self._loaded: bool = False

        if auto_load:
            self.load()

    @property
    def is_loaded(self) -> bool:
        """Check if word list has been loaded."""
        return self._loaded

    def load(self) -> None:
        """
        Load word list from file.

        Raises:
            WordListNotFoundError: If the word list file doesn't exist.
        """
        path = self._resolve_wordlist_path()
        try:
            with open(path, "r", encoding="utf-8") as f:
                words = f.read().splitlines()
        except FileNotFoundError as exc:
            raise WordListNotFoundError(f"Word list not found at: {path}") from exc

        self._load_from_words(words)

    def _load_from_words(self, words: List[str]) -> None:
        """
        Load words from a list. Useful for testing with small word sets.

        Args:
            words: List of words (will be uppercased).
        """
        self._anagram_map = {}
        self._length_map = {}

        for word in words:
            word = word.strip().upper()
            if not word:
                continue

            sorted_key = "".join(sorted(word))

            # build anagram map: sorted letters -> list of words
            self._anagram_map.setdefault(sorted_key, []).append(word)

        # build length map: length -> list of sorted keys
        for sorted_key in self._anagram_map:
            length = len(sorted_key)
            self._length_map.setdefault(length, []).append(sorted_key)

        self._loaded = True

    def generate(
        self,
        length: Optional[int] = None,
        *,
        difficulty: Optional[Difficulty] = None,
    ) -> Puzzle:
        """
        Generate a solvable puzzle.

        Pass length directly or use difficulty preset.
        Difficulty ranges: EASY=2-4, MEDIUM=5-6, HARD=7-8, EXPERT=9-12

        Args:
            length: Word length (required if difficulty not set).
            difficulty: Difficulty preset (overrides length).

        Returns:
            Puzzle with scrambled letters that has valid solutions.

        Raises:
            WordListNotLoadedError: If word list not loaded.
            InvalidLengthError: If no words of that length exist.
            ValueError: If neither length nor difficulty specified.
        """
        self._ensure_loaded()

        actual_length = self._resolve_length(length, difficulty)

        if actual_length not in self._length_map:
            raise InvalidLengthError(
                f"No words of length {actual_length}. "
                f"Available: {sorted(self._length_map)}"
            )

        # shuffle the keys and try each one until we find one that works
        keys = self._length_map[actual_length].copy()
        random.shuffle(keys)

        for sorted_key in keys:
            words_for_key = self._anagram_map[sorted_key]
            scrambled = get_non_anagram_word(sorted_key, words_for_key, self._anagram_map)
            if scrambled is not None:
                return Puzzle(
                    scrambled=scrambled,
                    is_solvable=True,
                    difficulty=difficulty or self._length_to_difficulty(actual_length),
                    _solution_key=sorted_key,
                )

        # edge case: all possible shuffles are valid words
        raise InvalidLengthError(
            f"Could not generate puzzle of length {actual_length}. "
            "All permutations are valid words."
        )

    def generate_unsolvable(self, length: int) -> Puzzle:
        """
        Generate a puzzle that has no valid solution.

        Takes a valid word and changes one letter to make it unsolvable.

        Args:
            length: Desired word length.

        Returns:
            Puzzle with is_solvable=False.

        Raises:
            WordListNotLoadedError: If word list not loaded.
            InvalidLengthError: If length is invalid.
            UnsolvablePuzzleGenerationError: If unable to generate.
        """
        self._ensure_loaded()

        if length < MIN_WORD_LENGTH:
            raise InvalidLengthError(
                f"Length must be at least {MIN_WORD_LENGTH}."
            )

        if length not in self._length_map:
            raise InvalidLengthError(
                f"No words of length {length} to base unsolvable puzzle on. "
                f"Available: {sorted(self._length_map)}"
            )

        keys = self._length_map[length].copy()
        random.shuffle(keys)

        # go through each key and try changing letters
        for sorted_key in keys:
            for pos in range(len(sorted_key)):
                for letter_offset in range(26):
                    new_letter = chr(ord("A") + letter_offset)
                    new_word = sorted_key[:pos] + new_letter + sorted_key[pos + 1:]
                    new_sorted = "".join(sorted(new_word))

                    # check if this creates an unsolvable puzzle
                    if new_sorted not in self._anagram_map:
                        scrambled = shuffle_word(new_word)
                        if scrambled:
                            return Puzzle(
                                scrambled=scrambled,
                                is_solvable=False,
                                difficulty=self._length_to_difficulty(length),
                                _solution_key=new_sorted,
                            )

        raise UnsolvablePuzzleGenerationError(
            f"Could not generate unsolvable puzzle of length {length}."
        )

    def verify(self, puzzle: Puzzle, answer: str) -> PuzzleResult:
        """
        Check if an answer is correct.

        Args:
            puzzle: The puzzle being solved.
            answer: User's answer (case insensitive).

        Returns:
            PuzzleResult with is_correct and all valid solutions.

        Raises:
            WordListNotLoadedError: If word list not loaded.
        """
        self._ensure_loaded()

        normalized_answer = answer.strip().upper()
        all_solutions = self.get_solutions(puzzle)
        is_correct = normalized_answer in all_solutions

        return PuzzleResult(
            is_correct=is_correct,
            submitted_answer=normalized_answer,
            all_valid_solutions=all_solutions,
        )

    def get_solutions(self, puzzle: Puzzle) -> List[str]:
        """
        Get all valid solutions for a puzzle.

        Args:
            puzzle: The puzzle to solve.

        Returns:
            List of valid words, empty if unsolvable.
        """
        self._ensure_loaded()

        if not puzzle.is_solvable:
            return []

        # pylint: disable=protected-access
        return self._anagram_map.get(puzzle._solution_key, []).copy()

    def get_available_lengths(self) -> List[int]:
        """
        Get all word lengths in the word list.

        Returns:
            Sorted list of available lengths.
        """
        self._ensure_loaded()
        return sorted(self._length_map)

    # helpers for class

    def _resolve_wordlist_path(self) -> Path:
        """
        Find the word list file by searching common locations.

        Returns:
            Path to the word list file.

        Raises:
            WordListNotFoundError: If no word list found.
        """
        if self._wordlist_path and self._wordlist_path.exists():
            return self._wordlist_path

        package_file = Path(__file__)
        search_paths = [
            Path.cwd() / DEFAULT_WORDLIST_FILENAME,
            package_file.parent.parent.parent / DEFAULT_WORDLIST_FILENAME,
            package_file.parent / "data" / DEFAULT_WORDLIST_FILENAME,
        ]

        for path in search_paths:
            if path.exists():
                return path

        raise WordListNotFoundError(
            "Could not find sowpods.txt. "
            "Provide wordlist_path or place sowpods.txt in the project root."
        )

    def _ensure_loaded(self) -> None:
        """Raise error if word list not loaded."""
        if not self._loaded:
            raise WordListNotLoadedError(
                "Word list not loaded. Call load() first or use auto_load=True."
            )

    def _resolve_length(
        self, length: Optional[int], difficulty: Optional[Difficulty]
    ) -> int:
        """Figure out the actual length from params."""
        if difficulty is not None:
            min_len, max_len = DIFFICULTY_LENGTH_RANGES[difficulty]
            available = [
                word_len for word_len in self._length_map
                if min_len <= word_len <= max_len
            ]
            if not available:
                raise InvalidLengthError(
                    f"No words for difficulty {difficulty.value} "
                    f"(length {min_len}-{max_len})."
                )
            return random.choice(available)

        if length is None:
            raise ValueError("Either length or difficulty must be specified.")

        if length < MIN_WORD_LENGTH:
            raise InvalidLengthError(
                f"Length must be at least {MIN_WORD_LENGTH}."
            )

        return length

    def _length_to_difficulty(self, length: int) -> Difficulty:
        """Map word length to difficulty level."""
        for diff, (min_len, max_len) in DIFFICULTY_LENGTH_RANGES.items():
            if min_len <= length <= max_len:
                return diff
        return Difficulty.EXPERT
