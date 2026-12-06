# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value

import copy
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        res = []

        for idx in range(0, len(pairs)):
            curr_element = pairs[idx]
            sort = idx - 1

            while sort >=0 and  curr_element.key < pairs[sort].key:
                pairs[sort+1] = pairs[sort]
                sort -= 1
            
            pairs[sort+1] = curr_element
            res.append(copy.deepcopy(pairs))


        return res

                


        

        