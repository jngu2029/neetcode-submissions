class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_map = {}
        for i in range(len(nums)):
            num_map[nums[i]] = num_map.get(nums[i], 0) + 1
            if num_map[nums[i]] > 1:
                return True
        return False