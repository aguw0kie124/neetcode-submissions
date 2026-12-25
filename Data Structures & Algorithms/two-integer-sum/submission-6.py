class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #Obvious: Nested for loops for each number O(n^2)
        #Optimal: Keep a store of values we already seen
        #Loop through each value in the nums and calculate complement
        #complement (value needed to reach target) = target - nums[i] at index i
        #return indx of complement and i
        #if we havent seen complement already, store it in seen
        # since we return indexes, a dictionary mapping values to indexes is the optimal data structuer
        seen = dict()

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement], i]
            
            seen[nums[i]] = i
        

