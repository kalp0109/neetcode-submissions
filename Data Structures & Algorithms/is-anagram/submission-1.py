class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count={}

        for ch in s:
            count[ch] = count.get(ch,0)+1

        for char in t:
            if count.get(char, 0) <= 0:
                return False
            count[char]-=1
        
        return True
