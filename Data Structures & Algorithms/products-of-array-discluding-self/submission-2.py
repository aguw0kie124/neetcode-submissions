class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        
        
        for i in range(1, n):
            result[i] = result[i - 1] * nums[i - 1]
        
        suffix = 1
        for j in range(n - 2, -1, -1):
            suffix *= nums[j + 1]
            result[j] *= suffix
        
        return result