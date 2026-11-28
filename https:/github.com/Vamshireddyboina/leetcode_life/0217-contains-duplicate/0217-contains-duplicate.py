class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        t=set(nums)
        if len(nums)==len(t):
            return False
        else:
            return True

            
            
            
                

        