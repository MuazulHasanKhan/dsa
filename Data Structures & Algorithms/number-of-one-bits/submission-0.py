class Solution:
    def hammingWeight(self, n: int) -> int:
        num = n
        res = 0
        while num:
            c = num^1
            if num - 1 == c:
                res += 1
            num = num >> 1

        return res
                


        