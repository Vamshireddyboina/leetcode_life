class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n=0
        for zi in range(0,len(nums)):
            if nums[zi]!=0:
                nums[zi],nums[n]=nums[n],nums[zi]
                n+=1
                



        