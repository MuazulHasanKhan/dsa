from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for i in range(len(strs)):
            list_ = list(strs[i])
            list_.sort()
            list_ = tuple(list_)

            
            hashmap[list_].append(strs[i])
            
        return list(hashmap.values())
