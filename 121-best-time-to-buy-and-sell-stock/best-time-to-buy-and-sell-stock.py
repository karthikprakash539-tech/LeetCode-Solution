class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        m=prices[0]
        p=0
        for i in prices:
            if i<m:
                m=i
            if i-m>p:
                p=i-m
        return p