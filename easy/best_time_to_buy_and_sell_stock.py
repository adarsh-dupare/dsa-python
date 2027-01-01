"""LeetCode 121. Best Time to Buy and Sell Stock (Easy)

Problem: Given daily prices, find the maximum profit from one buy and one later
sell. Return 0 if no profit is possible.

Approach: Track the lowest price seen so far and the best profit on each day.

Time complexity: O(n)
Space complexity: O(1)
"""


def max_profit(prices: list[int]) -> int:
    min_price = float("inf")
    best_profit = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > best_profit:
            best_profit = price - min_price
    return best_profit
