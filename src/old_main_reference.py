
from collections import defaultdict
import json
from operator import length_hint
from random import choice, shuffle
from itertools import permutations as get_permutations
import random 
# Words file can be found here 
DICTIONARY = open("./sowpods.txt")
WORDS = DICTIONARY.read().splitlines()

OUTPUT_FILE = open("./output.json", "w")


# main feautres:
# Library to read from a list of words and create 2 indices:
# map1: map between the sorted word and the possible anagramsin the word list
# map2: map between the length of the word and all the word keys from the previous map of that length
# can give an unsolvable solve_puzzle
#   this should return the original word and the unsolvable word
# can give all the solutions for a given word
#   this should return a list of all the solutions
# can give a solvable puzzle
#   this should return a solvable puzzle
    # to get this we pick a random word for the given length from the map2 and then shuffle it using the shuffle_word function and check if it is not equal to any word in the word list for that wordKey, if it is not then we return the shuffled word, if it is then we keep trying to shuffle the letters and if still not then we try again with the next word in the list
# can check if solution is correct
#   this should return True if the solution is correct, False otherwise


# TESTS:
# test 1: give_unsolvable_puzzle
# check for 3 words of length 3, 4, 5 each
# test 2: give_all_solutions
# check for 3 words of length 3, 4, 5 each
# test 3: give_solvable_puzzle
# check for 3 words of length 3, 4, 5 each
    # in this make sure the generated puzzle is not the solution to the puzzle
# test 4: check_solution




def shuffle_word(word):
    shuffled_word = word
    attempts = 0
    max_attempts = 4
    
    while shuffled_word == word and attempts < max_attempts:
        word_list = list(word)
        random.shuffle(word_list)
        shuffled_word = ''.join(word_list)
        attempts += 1
    
    return shuffled_word

# random shuffle of the word                                                                                            
def get_non_anagram_word(word, word_map):
    max_attempts = 100
    attempts = 0
    original_list = word_map[word]
    while True:
        shuffled_word = shuffle_word(word)
        if shuffled_word not in original_list and shuffled_word not in word_map.keys():
            return shuffled_word
        else:
            attempts += 1
            if attempts > max_attempts:
                return None
                      


def build_index():
    """Build a map with all the words in the dictionary by sorted word"""
    word_map = {}
    for word in WORDS:
        sorted_word = sorted(word)
        # if sorted_word not in word_map:
            #add word to the map
        sorted_word_key = ''.join(sorted_word)
        if sorted_word_key in word_map:
            word_map[sorted_word_key].append(word)
        else:
            word_map[sorted_word_key] = [word]


    length_map = {}
    for word in word_map.keys():
        length = len(word)
        if length not in length_map:
            length_map[length] = [word]
        length_map[length].append(word)

    # //output this to output.json
    json.dump(word_map, OUTPUT_FILE)
    return word_map, length_map

# // function to give all the solutions
def give_all_solutions(word: str, word_map: dict):
    # based on the given word, find all the anagrams of the word
    # for key in word_map.keys():
    #go through all the permutations of the key and print it
    sorted_word = ''.join(sorted(word))
    if sorted_word in word_map:
        return word_map[sorted_word]
    return None

# funtion for givning unsolvable puzzles:
# def give_unsolvable_puzzle(word_map: dict):
# got through taht new map of length-> words list , generate a word that is not in the list, 
# this can just be like increase the last letter of the word and check if it is in the list, if not then try again with the next letter, instead of trying all the permutaions

def give_unsolvable_puzzle(length: int, length_map: dict, word_map: dict):
    #got through taht new map of length-> words list , generate a word that is not in the list, 
    # this can just be like increase the last letter of the word and check if it is in the list, if not then try again with the next letter, instead of trying all the permutaions
    # for this function i would go through the list of word keys for that length
    # for that word key change the letters and see if it is an anagram with any of the words in the word key list
    # if yes try again with changing that letter 26 times, if no move to the next letter and check again
    # if no again, move the the next word in key list and do the same thing
    word_key_list = list(length_map[length])
    shuffle(word_key_list)
    for word in word_key_list:
        for j in range(len(word)):
            for i in range(26):
                # Create new word by replacing character at position j with a different letter
                # Try all 26 letters of the alphabet at this position
                new_word = word[:j] + chr(ord('A') + i) + word[j+1:]
                # Check if this new word's sorted form is not in our word_map
                # (meaning it has no valid anagrams)
                sorted_new_word = ''.join(sorted(new_word))
                if sorted_new_word not in word_map:
                    print("new_word: ", new_word)
                    return word, shuffle_word(new_word)
    return None


def generrate_puzzle( length: int, word_map: dict, length_map: dict):
    #based on the given length in the keys of the map pick a random key of the length specified and return the value of the key
    # choice is a function from the random module that selects a random element from a sequence
    # It's imported at the top: from random import choice

# clean up bugs, tests, requiremetnts,should be like a library, unolvable puzzles, implement a function to give all the solutions
    #TODO: solve time comlexity using my approach
    # use a map with storing a length as a key and all the words of that length as a value

    if length in length_map:
        word_key_list = length_map[length]
        # for corner cases if all possible anagrams of the word are there
        # we need to go to another word so that we do not give an already solved puzzle
        shuffle(word_key_list)
        for word in word_key_list:
            non_anagram_word = get_non_anagram_word(word, word_map)
            if non_anagram_word is not None:
                return non_anagram_word
        return None
    else:
        return None



def solve_puzzle(input_word: str, original_word: str, word_map: dict):
    # based on the given word, find all the anagrams of the word
        # for key in word_map.keys():
        #go through all the permutations of the key and print it

    sorted_word = ''.join(sorted(original_word))
    if sorted_word in word_map:
       word_list = word_map[sorted_word]
       if input_word in word_list:
           print("Word found")
           return True
       else:
           print("Word not found")
           return False
    else:
        return False


if __name__ == "__main__":
    word_map, length_map = build_index()
    #input length
    length = int(input("Enter the length of the word: "))
    original_word, unsolvable_word = give_unsolvable_puzzle(length, length_map, word_map)
    print("original_word: ", original_word)
    print("unsolvable_word: ", unsolvable_word)
    solvable_original_word = generrate_puzzle(length, word_map, length_map)
    print(solvable_original_word)
    #take an input of the word to solve

    input_word = input("Enter the word to solve: ")
    solve_puzzle(input_word, solvable_original_word,  word_map)

    print("All solutions: ", give_all_solutions(input_word, word_map))
    
    print("Hello, anagram!")
