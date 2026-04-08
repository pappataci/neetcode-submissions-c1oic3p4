class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyingPrice, maxProfit = 100, 0
        for price in prices: 
            if price < buyingPrice:
                buyingPrice = price
            if price - buyingPrice:
                maxProfit =max( maxProfit, price - buyingPrice)

        return maxProfit