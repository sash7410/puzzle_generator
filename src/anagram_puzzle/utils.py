"""
Utility functions for the anagram puzzle library.
"""

import random
from typing import List, Optional, Set
MAX_SHUFFLE_ATTEMPTS = 4
MAX_ANAGRAM_SHUFFLE_ATTEMPTS = 100


def shuffle_word(word: str) -> Optional[str]:
    """
    Shuffle letters of a word.

    Args:
        word: Word to shuffle.

    Returns:
        Shuffled word different from original, or None if couldn't shuffle.
    """
    if len(word) <= 1:
        return None

    letters = list(word)
    for _ in range(MAX_SHUFFLE_ATTEMPTS):
        random.shuffle(letters)
        result = "".join(letters)
        if result != word:
            return result

    return None


def get_non_anagram_word(
    sorted_key: str,
    existing_words: List[str],
    anagram_map: dict,
) -> Optional[str]:
    """
    Shuffle the word but make sure result is not a valid word.

    We don't want to accidentally give away the answer.

    Args:
        sorted_key: The sorted letters.
        existing_words: Words that are valid anagrams (to avoid).
        anagram_map: Map of sorted keys to valid words.

    Returns:
        Shuffled string not in word list, or None if unable.
    """
    existing_set: Set[str] = set(existing_words)

    for _ in range(MAX_ANAGRAM_SHUFFLE_ATTEMPTS):
        shuffled = shuffle_word(sorted_key)
        if shuffled is None:
            continue
        if shuffled not in existing_set and shuffled not in anagram_map:
            return shuffled

    return None
