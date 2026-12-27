class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        fre={}
        first={}
        last={}
        for i in range(len(nums)):
            n=nums[i]
            fre[n]=fre.get(n,0)+1
            if n not in first:
                first[n]=i
            last[n]=i
        d=max(fre.values())
        r=len(nums)
        for n in fre:
            if fre[n]==d:
                l=last[n]-first[n]+1
                r=min(r,l)
        return r