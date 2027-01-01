# DSA Practice in Python

Daily data structures and algorithms practice. Each day has **4 Easy**, **2 Medium** and **1 Hard** problem, all solved in Python.

## Daily Plan

| Difficulty | Count per day |
| --- | --- |
| Easy | 4 |
| Medium | 2 |
| Hard | 1 |
| **Total** | **7** |

## Progress Report Card

### Day 1 — 01 January 2027 (7 / 7 solved)

| # | Problem | Difficulty | Approach | Time | Space | File |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Two Sum (LeetCode 1) | Easy | Hash map of seen values | O(n) | O(n) | `easy/two_sum.py` |
| 2 | Valid Parentheses (LeetCode 20) | Easy | Stack matching | O(n) | O(n) | `easy/valid_parentheses.py` |
| 3 | Best Time to Buy and Sell Stock (LeetCode 121) | Easy | Track minimum price so far | O(n) | O(1) | `easy/best_time_to_buy_and_sell_stock.py` |
| 4 | Merge Two Sorted Lists (LeetCode 21) | Easy | Dummy node + tail pointer | O(n + m) | O(1) | `easy/merge_two_sorted_lists.py` |
| 5 | Longest Substring Without Repeating Characters (LeetCode 3) | Medium | Sliding window with last index map | O(n) | O(n) | `medium/longest_substring_without_repeating_characters.py` |
| 6 | Group Anagrams (LeetCode 49) | Medium | Sorted word as dictionary key | O(n * k log k) | O(n * k) | `medium/group_anagrams.py` |
| 7 | Trapping Rain Water (LeetCode 42) | Hard | Two pointers with max walls | O(n) | O(1) | `hard/trapping_rain_water.py` |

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
│   └── test_solutions.py
└── README.md
```

## Run Tests

```bash
pip install pytest
pytest -q
```

All 7 solutions pass their tests, including edge cases (empty input, single element, duplicates).
