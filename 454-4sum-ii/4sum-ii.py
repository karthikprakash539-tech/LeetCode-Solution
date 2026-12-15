class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        fre={}
        for a in nums1:
            for b in nums2:
                total=a+b
                fre[total]=fre.get(total,0)+1
        count=0
        for c in nums3:
            for d in nums4:
                total=-(c+d)
                if total in fre:
                    count+=fre[total]
        return count