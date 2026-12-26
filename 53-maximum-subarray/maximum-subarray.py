class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        t=nums[0]
        c=nums[0]
        for i in range(1,len(nums)):
            c=max(nums[i],c+nums[i])
            t=max(t,c)
        return t
        