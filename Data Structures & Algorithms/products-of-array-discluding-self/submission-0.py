class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        #get cumulative products from left to right by:
            # muliplying nums[i] by prefix (numbers before self)
            # updating prefix by multiplying by the next nums[i]
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        #get cumulative products from right to left by:
            # multiplying nums[i] by postfix (numbers after self)
            # updating postfix by multiplying by the next nums[i] in reverse order
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res