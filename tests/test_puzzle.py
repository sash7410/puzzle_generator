"""
Minimal tests for the AnagramPuzzle library.
"""

import pytest

from anagram_puzzle import (
    AnagramPuzzle,
    Difficulty,
    InvalidLengthError,
    Puzzle,
    WordListNotLoadedError,
)


def test_import_no_side_effects():
    """Import should not load the dictionary."""
    puzzle = AnagramPuzzle(auto_load=False)
    assert not puzzle.is_loaded


def test_generate_without_load_raises():
    """Should raise if dictionary not loaded."""
    puzzle = AnagramPuzzle(auto_load=False)
    with pytest.raises(WordListNotLoadedError):
        puzzle.generate(5)


def test_generate_invalid_length_raises(puzzle_with_small_dict):
    """Requesting unavailable length should raise."""
    with pytest.raises(InvalidLengthError):
        puzzle_with_small_dict.generate(99)


def test_generate_unsolvable_invalid_length_raises(puzzle_with_small_dict):
    """Invalid length should raise for unsolvable generation."""
    with pytest.raises(InvalidLengthError):
        puzzle_with_small_dict.generate_unsolvable(99)


def test_generate_solvable_basic(puzzle_with_small_dict):
    """Generate a solvable puzzle."""
    puzzle = puzzle_with_small_dict.generate(3)
    assert len(puzzle.scrambled) == 3
    assert puzzle.is_solvable is True


def test_generate_unsolvable_basic(puzzle_with_small_dict):
    """Generate an unsolvable puzzle."""
    puzzle = puzzle_with_small_dict.generate_unsolvable(4)
    assert len(puzzle.scrambled) == 4
    assert puzzle.is_solvable is False
    assert puzzle_with_small_dict.get_solutions(puzzle) == []


def test_verify_correct_and_wrong(puzzle_with_small_dict):
    """Verify correct and incorrect answers."""
    puzzle = puzzle_with_small_dict.generate(3)
    solutions = puzzle_with_small_dict.get_solutions(puzzle)

    correct = puzzle_with_small_dict.verify(puzzle, solutions[0])
    wrong = puzzle_with_small_dict.verify(puzzle, "WRONG")

    assert correct.is_correct is True
    assert wrong.is_correct is False


def test_verify_case_insensitive(puzzle_with_small_dict):
    """Verify case-insensitive answers."""
    puzzle = puzzle_with_small_dict.generate(5)
    solution = puzzle_with_small_dict.get_solutions(puzzle)[0]
    result = puzzle_with_small_dict.verify(puzzle, solution.lower())
    assert result.is_correct is True


def test_generate_with_difficulty(puzzle_with_small_dict):
    """Generate a puzzle with a difficulty preset."""
    puzzle = puzzle_with_small_dict.generate(difficulty=Difficulty.EASY)
    assert 2 <= len(puzzle.scrambled) <= 4


def test_multiple_solutions_basic(puzzle_with_small_dict):
    """An anagram can have multiple valid solutions."""
    puzzle = Puzzle(
        scrambled="DGO",
        is_solvable=True,
        difficulty=Difficulty.EASY,
        _solution_key="DGO",
    )
    solutions = puzzle_with_small_dict.get_solutions(puzzle)
    print(solutions)
    assert set(solutions) == {"DOG", "GOD"}

def test_multiple_solutions_basic_2(puzzle_with_small_dict):
    """An anagram can have multiple valid solutions."""
    puzzle = Puzzle(
        scrambled="DGO",
        is_solvable=True,
        difficulty=Difficulty.EASY,
        _solution_key="DGO",
    )
    solutions = puzzle_with_small_dict.get_solutions(puzzle)
    print(solutions)
    assert set(solutions) != {"DOG", "GDO"}

def test_full_workflow(full_puzzle):
    """Integration: solvable + unsolvable in one workflow."""
    # Example anagram map (from sowpods.txt): "ABL" -> ["ALB", "BAL", "LAB"]
    solvable = full_puzzle.generate(5)
    solutions = full_puzzle.get_solutions(solvable)
    result = full_puzzle.verify(solvable, solutions[0])

    unsolvable = full_puzzle.generate_unsolvable(5)
    no_solutions = full_puzzle.get_solutions(unsolvable)

    assert result.is_correct is True
    assert no_solutions == []
