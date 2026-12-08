class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        self.memo  = {}

        def dfs(curr_sum, i):
            if i >= len(nums) and curr_sum != target:
                return 0

            if i == len(nums) and curr_sum == target:
                return 1

            result = 0

            if (curr_sum + nums[i], i +1) not in self.memo:
                result += dfs(curr_sum + nums[i], i +1)
            else:
                result += self.memo[(curr_sum + nums[i], i +1)]


            if (curr_sum - nums[i], i +1) not in self.memo:
                result += dfs(curr_sum - nums[i], i +1)
            else:
                result += self.memo[(curr_sum - nums[i], i +1)]
            
            self.memo[(curr_sum, i)] = result
            return result

        return dfs(0, 0)



        