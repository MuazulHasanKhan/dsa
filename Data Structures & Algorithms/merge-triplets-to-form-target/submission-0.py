class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        found = set()

        for t in triplets:
            # Skip any triplet that would overshoot the target
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue

            # Record which target positions this valid triplet can satisfy
            for i, val in enumerate(t):
                if val == target[i]:
                    found.add(i)

        return len(found) == 3



        