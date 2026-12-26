class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bucket sort, optimal approach. mapps frequencies to values
        buckets = [[] for i in range(len(nums) + 1)]
        #maps values to their frequencies
        counts = Counter(nums)

        #basically reverses counts and creates a map of frequencies mapped to each number that has that frequency
        for num in counts:
            freq = counts[num]
            buckets[freq].append(num)
        
        result = []

        for freq in reversed(buckets):
            for num in freq:
                result.append(num)

                if len(result) == k:
                    return result

