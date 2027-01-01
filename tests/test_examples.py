"""Run every docstring example in the solution files with doctest."""

import doctest
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

MODULES = [
    "easy.two_sum",
    "easy.valid_parentheses",
    "easy.best_time_to_buy_and_sell_stock",
    "easy.merge_two_sorted_lists",
    "medium.longest_substring_without_repeating_characters",
    "medium.group_anagrams",
    "hard.trapping_rain_water",
]


def test_docstring_examples_for_all_solutions():
    for name in MODULES:
        module = importlib.import_module(name)
        result = doctest.testmod(module, verbose=False)
        assert result.attempted > 0, f"{name} has no docstring examples"
        assert result.failed == 0, f"{name} has failing docstring examples"
