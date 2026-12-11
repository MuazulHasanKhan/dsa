class Solution:
    def jump(self, nums: List[int]) -> int:

        self.memo = [-1]*len(nums)
        
        def dfs(i):
            if i == len(nums) - 1:
                return 0

            if i >= len(nums) or nums[i] == 0 :
                return float('inf')

            if self.memo[i] != -1:
                return self.memo[i]

            res = float('inf')
            for j in range(1, nums[i] + 1):
                next_ = dfs(i + j)
                
                res = min(res, 1 + next_)

            self.memo[i] = res

            return self.memo[i]



        return dfs(0)