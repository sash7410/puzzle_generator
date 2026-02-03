#!/usr/bin/env python3
"""
Demo script for the Anagram Puzzle Library.
Run with: python src/demo.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from anagram_puzzle import (  # pylint: disable=wrong-import-position
    AnagramPuzzle,
    InvalidLengthError,
    UnsolvablePuzzleGenerationError,
    WordListNotFoundError,
    WordListNotLoadedError,
)


def main():
    """Run a simple CLI demo."""
    print("=" * 50)
    print("Anagram Puzzle Demo")
    print("=" * 50)
    print()

    print("Loading word list...")
    game = AnagramPuzzle(wordlist_path=Path(__file__).parent.parent / "sowpods.txt")
    print(f"Loaded! Available lengths: {game.get_available_lengths()[:10]}...")
    print()

    try:
        length = int(input("Enter word length (3-10 recommended): "))
    except ValueError:
        print("Invalid input, using 5")
        length = 5

    # show an unsolvable puzzle first
    print()
    print("-" * 50)
    print("UNSOLVABLE PUZZLE (no valid answer exists):")
    print("-" * 50)
    try:
        unsolvable = game.generate_unsolvable(length)
        print(f"Scrambled: {unsolvable.scrambled}")
        print(f"Is solvable: {unsolvable.is_solvable}")
    except (InvalidLengthError, UnsolvablePuzzleGenerationError) as e:
        print(f"Could not generate: {e}")

    # now a solvable one
    print()
    print("-" * 50)
    print("SOLVABLE PUZZLE:")
    print("-" * 50)
    try:
        puzzle = game.generate(length)
        print(f"Scrambled: {puzzle.scrambled}")
        print(f"Difficulty: {puzzle.difficulty.value if puzzle.difficulty else 'unknown'}")
        print()

        user_answer = input("Your answer: ").strip()
        result = game.verify(puzzle, user_answer)

        if result.is_correct:
            print("Correct!")
        else:
            print("Wrong!")

        print(f"All solutions: {', '.join(result.all_valid_solutions)}")

    except (
        InvalidLengthError,
        WordListNotLoadedError,
        WordListNotFoundError,
    ) as e:
        print(f"Error: {e}")

    print()
    print("=" * 50)
    print("Done!")
    print("=" * 50)


if __name__ == "__main__":
    main()
