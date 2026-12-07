class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        buckets = [[] for i in range(len(nums) + 1)] 
        for n in freq:
            c = freq[n]
            buckets[c].append(n)
    
        res = []

        for c in range(len(buckets) - 1, 0, -1):
            for n in buckets[c]:
                res.append(n)
                if len(res) == k:
                    return res
                
        

    

        