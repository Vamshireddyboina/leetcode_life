class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cs=0
        ms=-inf
        for i in range(len(nums)):
            cs+=nums[i]
            if cs>ms:
                ms=cs
            if cs<0:
                cs=0
        return ms
        