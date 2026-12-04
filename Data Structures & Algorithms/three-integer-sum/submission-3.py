class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()

        for i in range(len(nums)):
            seen = set()
            for j in range(i + 1, len(nums)):
                k = -nums[i] - nums[j]
                if k in seen:
                    result.add(tuple(sorted((nums[i], nums[j], k))))
                seen.add(nums[j])
        
        return list(result)

        