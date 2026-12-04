class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = dict()

        for word in strs:
            key = str(sorted(word))
            if key not in freq:
                freq[key] = []
            freq[key].append(word)
        
        return list(freq.values())





            


            
    

        