class Solution:
    def check(self, nums: list[int]) -> bool:
        m=sorted(nums)
        n=len(nums)
        for i in range(1,n+1):
            t=nums[0]
            for j in range(0,len(nums)-1):
                nums[j]=nums[j+1]
            nums[n-1]=t
            if m==nums:
                return True
        return False
        