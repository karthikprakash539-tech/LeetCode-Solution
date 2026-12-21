class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        for i in words:
            for ch in i:
                if ch not in allowed:
                    break
            else:
                c+=1
        return c
