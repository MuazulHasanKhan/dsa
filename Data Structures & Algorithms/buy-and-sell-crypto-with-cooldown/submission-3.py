class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        self.memo = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i+1, buying) not in self.memo:
                cooldown = dfs(i+1, buying)
                self.memo[(i+1, buying)] = cooldown
            else:
                cooldown = self.memo[(i+1, buying)]

            if buying:
                if (i +1, not buying) not in self.memo:
                    buy = dfs(i +1, not buying) - prices[i]
                else:
                    buy = self.memo[(i +1, not buying) ] - prices[i]

                self.memo[(i, buying)] = max(cooldown, buy)
            else:
                if (i + 2, not buying) not in self.memo:
                    sell = dfs(i + 2, not buying) + prices[i]
                else:
                    sell = self.memo[(i +2, not buying) ] + prices[i]


                self.memo[(i, buying)] =  max(cooldown, sell)

            return self.memo[(i, buying)]

        return dfs(0, True)
            