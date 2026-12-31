class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = {nums[i]:i for i in range(len(nums))}

        for i in range(len(nums)):
            remaining = target - nums[i]
            if remaining in hashmap and hashmap[remaining] != i:
                return [i, hashmap[remaining]]

