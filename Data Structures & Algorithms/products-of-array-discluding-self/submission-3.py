class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        products = [1] * n

        #prefix
        for i in range(1, n):
            products[i] = products[i - 1] * nums[i - 1]

        #suffix
        suffix = 1
        for j in range(n - 2, -1, -1):
            suffix *= nums[j + 1]
            products[j] *= suffix
        
        return products