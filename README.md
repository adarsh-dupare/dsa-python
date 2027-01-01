# DSA Practice in Python

Daily data structures and algorithms practice. Each day has **4 Easy**, **2 Medium** and **1 Hard** problem, all solved in Python. Every solution has an approach note, complexity, docstring examples and tests.

## Daily Target

| Difficulty | Target per day |
| --- | --- |
| Easy | 4 |
| Medium | 2 |
| Hard | 1 |
| **Total** | **7** |

## Report Card

### Overall

| Day | Date | Easy | Medium | Hard | Total |
| --- | --- | --- | --- | --- | --- |
| Day 1 | 01 January 2027 | 4 / 4 | 2 / 2 | 1 / 1 | **7 / 7** |

### Day 1 — 01 January 2027

| # | Problem | Difficulty | Approach | Time | Space | Examples | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) (LC 1) | Easy | Hash map of seen values | O(n) | O(n) | 4 | Pass |
| 2 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) (LC 20) | Easy | Stack matching | O(n) | O(n) | 6 | Pass |
| 3 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) (LC 121) | Easy | Track minimum price so far | O(n) | O(1) | 3 | Pass |
| 4 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) (LC 21) | Easy | Dummy node + tail pointer | O(n + m) | O(1) | 3 | Pass |
| 5 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) (LC 3) | Medium | Sliding window with last index map | O(n) | O(n) | 5 | Pass |
| 6 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (LC 49) | Medium | Sorted word as dictionary key | O(n * k log k) | O(n * k) | 3 | Pass |
| 7 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (LC 42) | Hard | Two pointers with max walls | O(n) | O(1) | 4 | Pass |

**Day 1 score: 7 / 7 problems solved, all tests pass.**

## Checks

| Check | Command | Result |
| --- | --- | --- |
| Unit tests | `pytest -q` | 8 passed |
| Docstring examples | `python -m doctest easy/two_sum.py` | Pass |
| Examples test | `pytest -q tests/test_examples.py` | Pass |

## Project Structure

```
dsa-python/
├── easy/
│   ├── two_sum.py
│   ├── valid_parentheses.py
│   ├── best_time_to_buy_and_sell_stock.py
│   └── merge_two_sorted_lists.py
├── medium/
│   ├── longest_substring_without_repeating_characters.py
│   └── group_anagrams.py
├── hard/
│   └── trapping_rain_water.py
├── tests/
│   ├── test_solutions.py
│   └── test_examples.py
└── README.md
```

## Run Tests

```bash
pip install pytest
pytest -q
```

Each solution file also runs its own docstring examples when executed directly:

```bash
python easy/two_sum.py
python -m doctest -v hard/trapping_rain_water.py
```

## Example Style

Every solution file has this shape:

```python
"""Problem statement, approach, complexity and doctest examples."""


def solve(...):
    ...


if __name__ == "__main__":
    import doctest

    doctest.testmod()
```

The docstring examples are tested by `tests/test_examples.py`, so the examples in the code always match the real output.
