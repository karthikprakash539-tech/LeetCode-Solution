class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s=set()
        for i in edges:
            for j in i:
                if j in s:
                    return j
                    break
                s.add(j)