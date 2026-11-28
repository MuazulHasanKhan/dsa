class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # (0, 0) - > (x, y)
        # (x, y+1) -> down
        # (x+1, y) - > right

        memo = [[-1]*n for _ in range(m)]
        
        memo[m-1][n-1] = 1
        
        def explore(x, y):
            if x == n or y == m:
                return 0

            if memo[y][x] == -1:
                memo[y][x] = explore(x, y +1) + explore(x+1, y)
            
                

            return memo[y][x]

        return explore(0, 0)

            
        