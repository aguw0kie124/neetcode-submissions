from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1) #fixed length of sliding window
        subcount = Counter(s1)

        l,r = 0, n

        while r <= len(s2):
            if subcount == Counter(s2[l:r]):
                return True
            
            l += 1
            r += 1
        
        return False
