class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(0, n +1):
            res.append(self.utility(i))

        return res
    def utility(self, n:int):
        res = 0
        while n:
            c = n ^1
            if c == n -1:
                res += 1
            n = n >> 1

        return res