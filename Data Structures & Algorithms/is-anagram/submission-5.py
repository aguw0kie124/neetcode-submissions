class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_chars = defaultdict(int)
        t_chars = defaultdict(int)

        for c in range(len(s)):
            s_chars[s[c]] += 1
            t_chars[t[c]] += 1
        
        if s_chars != t_chars:
            return False
        
        return True

