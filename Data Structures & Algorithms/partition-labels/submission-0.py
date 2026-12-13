class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        dict_ = {}
        for i, value in enumerate(s):
            dict_[value] = i

        i = 0
        while i < len(s):
            curr_set = set()
            max_end = i
            curr_length = 0

            while i <= max_end:
                curr_set.add(s[i])
                max_end = max(max_end, dict_[s[i]])
                i += 1
                curr_length += 1


            res.append(curr_length)


        return res
        