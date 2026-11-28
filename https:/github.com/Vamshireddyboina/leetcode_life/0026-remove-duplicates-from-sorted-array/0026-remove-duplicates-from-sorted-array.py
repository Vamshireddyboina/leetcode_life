class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        ui=0
        for i in range(len(nums)):
            if nums[i]!=nums[ui]:
                ui+=1
                nums[i],nums[ui]=nums[ui],nums[i]
        return ui+1
        
        