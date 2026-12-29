# LeetCode 121. Best Time to Buy and Sell Stock (Easy)
# Buy on the cheapest day so far, sell later for maximum profit.
# Example: prices = [7,1,5,3,6,4] -> buy at 1, sell at 6 -> profit 5
class Solution:
    def maxProfit(self, prices):
        min_price = prices[0]   # sabse sasta din ab tak
        max_profit = 0          # sabse bada munafa ab tak
        for price in prices:
            if price < min_price:
                min_price = price
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit
        return max_profit
