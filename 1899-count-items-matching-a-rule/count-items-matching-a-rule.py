class Solution:
    def countMatches(self, items: list[list[str]], r: str, rv: str) -> int:
        c=0
        if r=="type":
            index=0
        elif r=="color":
            index=1
        else:
            index=2
        for i in items:
            if i[index]==rv:
                c+=1
        return c