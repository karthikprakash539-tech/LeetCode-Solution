class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        if len(nums)==0:
            return [[]]
        res=[]
        for i in range(len(nums)):
            a=nums[i]
            b=nums[:i]+nums[i+1:]
            for j in self.permute(b):
                res.append([a]+j)
        return res
        