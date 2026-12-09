class Solution:
    def canJump(self, nums: List[int]) -> bool:
        self.memo = [None]*len(nums)
        self.memo[-1] = True

        def dfs(i):
            if i >= len(nums) - 1:
                return self.memo[-1]

            if self.memo[i] != None:
                return self.memo[i]
            if nums[i] == 0:
                return False
           
            self.memo[i] =  False

            for steps in range(1, nums[i]+1):
                if dfs(i + steps):
                    self.memo[i] = True

            return self.memo[i]


        return dfs(0)