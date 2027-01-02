class Solution:
    def secondHighest(self, s: str) -> int:
        digits = []
        for i in s:
            if i.isdigit():
                if int(i) not in digits:
                    digits.append(int(i))
        digits.sort()
        if len(digits) < 2:
            return -1
        return digits[-2]