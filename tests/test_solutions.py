import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from easy.best_time_to_buy_and_sell_stock import max_profit
from easy.merge_two_sorted_lists import build_list, merge_two_lists, to_list
from easy.two_sum import two_sum
from easy.valid_parentheses import is_valid
from hard.trapping_rain_water import trap
from medium.group_anagrams import group_anagrams
from medium.longest_substring_without_repeating_characters import length_of_longest_substring


# --- Easy ---

def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2], 10) == []


def test_valid_parentheses():
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[]}") is True
    assert is_valid("(") is False
    assert is_valid("") is True


def test_max_profit():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1]) == 0


def test_merge_two_sorted_lists():
    merged = merge_two_lists(build_list([1, 2, 4]), build_list([1, 3, 4]))
    assert to_list(merged) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_lists(None, build_list([0]))) == [0]
    assert to_list(merge_two_lists(None, None)) == []


# --- Medium ---

def test_length_of_longest_substring():
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("dvdf") == 3
    assert length_of_longest_substring("") == 0


def test_group_anagrams():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    grouped = {frozenset(group) for group in result}
    assert grouped == {frozenset({"eat", "tea", "ate"}), frozenset({"tan", "nat"}), frozenset({"bat"})}
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]


# --- Hard ---

def test_trapping_rain_water():
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0
    assert trap([1, 2, 3]) == 0
    assert trap([3, 2, 1]) == 0
