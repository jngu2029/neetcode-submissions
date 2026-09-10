class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {} # value -> index

        #loop through
        for i, n in enumerate(nums):
            difference = target - n
            #check if difference is in map so that it doesn't return duplicate index
            if difference in hash:
                return [hash[difference], i]
            #otherwise, add each value to the map
            hash[n] = i