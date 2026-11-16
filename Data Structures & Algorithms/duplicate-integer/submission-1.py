class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dick = {}
        for n in nums:
            if n not in dick:
                dick[n] = 1
            else:
                dick[n] += 1
                return True
        return False
        
