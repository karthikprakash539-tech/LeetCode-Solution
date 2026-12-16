class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c=0
        ca=0
        for i in nums:
            if c==0:
                ca=i
            if ca==i:
                c+=1
            else:
                c-=1
        return ca
