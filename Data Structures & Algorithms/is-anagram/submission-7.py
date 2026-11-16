class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countmap = {}
        for char in s:
            countmap[char] = countmap.get(char, 0) + 1
        for char in t:
            countmap[char] = countmap.get(char,0) - 1

        for val in countmap:
            if countmap[val] != 0:
                return False
        return True