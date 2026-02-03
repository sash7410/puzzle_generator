# Anagram Puzzle

Python library for generating anagram puzzles. Built for a psychology research lab studying perfectionism - they needed puzzles of varying difficulty and also fake "unsolvable" puzzles that look real but have no answer.

## Features

- generate solvable anagram puzzles by word length or difficulty
- generate unsolvable puzzles (no valid anagram exists)
- verify if a given answer is correct
- get all possible solutions for a puzzle
- uses SOWPODS word list (267k words)

## How it works

```
1. load word list (sowpods.txt)
2. build two maps:
   - anagram_map: sorted letters -> list of words (e.g. "ACT" -> ["CAT", "ACT", "TAC"])
   - length_map: word length -> list of sorted letter keys of that length
3. to generate a solvable puzzle:
   - pick a random key from length_map for the given length
   - shuffle the letters
   - make sure the shuffled word is not already a valid word
   - if it is, keep shuffling or try another key
4. to generate an unsolvable puzzle:
   - take a valid word key and change one letter
   - check if the new sorted form exists in anagram_map
   - if not, we have an unsolvable puzzle
   - shuffle it and return
5. to verify an answer:
   - sort the letters of the puzzle
   - check if the answer is in the anagram_map for that key
```

## Setup

```bash
python --version  # Python 3.9+
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
# run the demo
python src/demo.py

# run tests
pytest tests/ -v
```

## Usage

```python
import sys
sys.path.insert(0, 'src')

from anagram_puzzle import AnagramPuzzle, Difficulty

# basic usage
game = AnagramPuzzle(wordlist_path='sowpods.txt')

# generate a 5 letter puzzle
puzzle = game.generate(5)
print(puzzle.scrambled)  # e.g. "PLPAE"

# check an answer
result = game.verify(puzzle, "APPLE")
print(result.is_correct)  # True

# get all solutions
solutions = game.get_solutions(puzzle)
print(solutions)  # ["APPLE", "AEPPL"]

# generate by difficulty (EASY=3-4, MEDIUM=5-6, HARD=7-8, EXPERT=9-12)
easy_puzzle = game.generate(difficulty=Difficulty.EASY)

# generate an unsolvable puzzle (for research)
fake = game.generate_unsolvable(5)
print(fake.is_solvable)  # False
```

## Project Structure

```
src/
  anagram_puzzle/
    __init__.py    # exports
    types.py       # types, exceptions
    puzzle.py      # main AnagramPuzzle class
  demo.py          # interactive demo
  old_main_refernce.py          # original implementation (reference)
tests/
  test_puzzle.py   # all tests
sowpods.txt        # word list file
```
