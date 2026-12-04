class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)
        for n in nums:
            if n - 1 not in nums:
                end = n + 1
                while end in nums:
                    end += 1
                longest = max(longest, end - n)
        
        return longest
        
