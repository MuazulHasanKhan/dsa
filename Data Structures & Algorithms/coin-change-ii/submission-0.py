class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        self.memo = {}

        def dfs(curr_amount, i):
            if curr_amount < 0:
                return 0
            
            if curr_amount == 0:
                return 1

            result = 0

            for coin in range(i, len(coins)):
                if (curr_amount - coins[coin], coin) not in self.memo:
                    result += dfs(curr_amount - coins[coin], coin  )
                else:
                    result += self.memo[(curr_amount - coins[coin], coin)]

            self.memo[(curr_amount, i)] = result
            return result


        return dfs(amount, 0)
        