class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        max_profit = 0
        for r in range(len(prices)):
            #profit
            if prices[r] > prices[l]:
                max_profit = max(max_profit, prices[r] - prices[l])
            else:
                #case r is less than l, means cheaper day to buy has been found
                l = r
            r += 1
        return max_profit