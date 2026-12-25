from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Counter just creates a hashmap of each characters frequency
        return Counter(s) == Counter(t)