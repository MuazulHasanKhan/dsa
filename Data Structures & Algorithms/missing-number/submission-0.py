class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum_ = (len(nums)*(len(nums) + 1))//2

        return sum_ - sum(nums)
