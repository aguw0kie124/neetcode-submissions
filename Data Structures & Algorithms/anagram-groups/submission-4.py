#store each first instance of an anagram as a key in a dictionary with values as a list
#every value after that one that is an anagam of it gets appended to the list
#return all lists in the end


from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #default dict to initialize all values with empty lists
        groups = defaultdict(list)

        for s in strs:
            groups["".join(sorted(s))].append(s)
        
        return list(groups.values())