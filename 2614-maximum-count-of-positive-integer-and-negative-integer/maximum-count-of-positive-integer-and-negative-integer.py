class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        a=[]
        b=[]
        for i in nums:
            if i>0:
                a.append(i)
            elif i<0:
                b.append(i)
        return max(len(a),len(b))
