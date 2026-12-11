class Solution:
    def countAnagrams(self, s: str) -> int:
        mod=10**9+7
        ans=1
        for word in s.split():
            fre={}
            for ch in word:
                fre[ch]=fre.get(ch,0)+1
            total=1
            for i in range(1,len(word)+1):
                total=(total*i)%mod
            for count in fre.values():
                fact=1
                for i in range(1,count+1):
                    fact=(fact*i)%mod
                total=total*pow(fact,mod-2,mod)%mod
            ans=ans*total%mod
        return ans
                