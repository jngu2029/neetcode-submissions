class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        characters = {}
        characters2 = {}
        for char in s:
            characters[char] = characters.get(char, 0) + 1
        
        for char in t:
            characters2[char] = characters2.get(char, 0) + 1

        return characters == characters2