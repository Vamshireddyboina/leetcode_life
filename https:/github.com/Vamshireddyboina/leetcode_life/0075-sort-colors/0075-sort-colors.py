class Solution:
    def sortColors(self, nums: list[int]) -> None:
        for i in range(len(nums)-1):
            t=i
            for j in range(i,len(nums)):
                if nums[j]<nums[t]:
                    t=j
            nums[i],nums[t]=nums[t],nums[i]
        return nums

        
        
        