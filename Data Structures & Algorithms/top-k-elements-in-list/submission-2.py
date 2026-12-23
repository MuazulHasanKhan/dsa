from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       # min heap -ve
       dict_ = dict(Counter(nums))
       heap = []

       for key, value in dict_.items():
           heapq.heappush(heap, (-value, key))

       res = []

       while len(res) < k:
        _, element = heapq.heappop(heap)
        res.append(element)
       

       


       return res
        
        


    