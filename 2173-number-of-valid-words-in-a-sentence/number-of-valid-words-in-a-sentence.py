class Solution:
    def countValidWords(self, sentence: str) -> int:
        a=sentence.split()
        c=0
        for w in a:
            valid=True
            h=0
            for i,ch in enumerate(w):
                if ch.isdigit():
                    valid=False
                    break
                if ch=="-":
                    h+=1
                    if h>1 or i==0 or i==len(w)-1:
                        valid=False
                        break
                    if not w[i-1].islower() or not w[i+1].islower():
                        valid=False
                        break
                elif ch in "!, .":
                    if i!=len(w)-1:
                        valid=False
                        break
                elif not ch.islower():
                    valid=False
                    break
            if valid:
                c+=1
        return c