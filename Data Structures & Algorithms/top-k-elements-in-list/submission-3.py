class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        counts = [(c,n) for n, c in freq.items()]
        heapq.heapify_max(counts)
        res = []
        for i in range(k):
            res.append(heapq.heappop_max(counts)[1])
        return res
        