class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()

        for s in strs:
            key = str(sorted(s))
            if key not in groups:
                groups[key] = []
            
            groups[key].append(s)
        
        return list(groups.values())

            


            
    

        