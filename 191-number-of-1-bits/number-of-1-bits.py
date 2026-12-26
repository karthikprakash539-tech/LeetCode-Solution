class Solution:
    def hammingWeight(self, n: int) -> int:
        c=bin(n)
        return c.count("1")