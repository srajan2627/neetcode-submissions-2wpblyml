class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        d1 = 0
        d2 = 1
        profit = 0
        ans = 0

        while d2 < len(prices):
            if prices[d1] > prices[d2]:
                d1 += 1
                d2 += 1
            else:
                profit = prices[d2] - prices[d1]
                ans = max(ans,profit)
                d2 += 1
            
        return ans
