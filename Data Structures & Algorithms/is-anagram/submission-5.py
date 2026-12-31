class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        tracker = [0]*26

        for i in s:
            tracker[ord(i) - ord('a')] += 1

        for j in t:
            tracker[ord(j) - ord('a')] -= 1
            if tracker[ord(j) - ord('a')] <0:
                return False

        return True
