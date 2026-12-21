class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        m=max(candies)
        a=[]
        for i in candies:
            if i+extraCandies>=m:
                a.append(True)
            else:
                a.append(False)
        return a