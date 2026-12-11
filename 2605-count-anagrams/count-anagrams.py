class Solution:
    def countAnagrams(self, s: str) -> int:
        MOD = 10**9 + 7
        ans = 1
        for word in s.split():
            freq = {}
            for ch in word:
                freq[ch] = freq.get(ch, 0) + 1
            total = 1
            for i in range(1, len(word) + 1):
                total = (total * i) % MOD
            for count in freq.values():
                fact = 1
                for i in range(1, count + 1):
                    fact = (fact * i) % MOD
                total = total * pow(fact, MOD - 2, MOD) % MOD
            ans = ans * total % MOD
        return ans
