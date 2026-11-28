class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # m=0
        # e=0
        # if len(nums)==1:
        #     return nums[0]
        # else:
        #     for i in range(len(nums)):
        #         f=0
        #         for j in range(i,len(nums)):
        #             if nums[i]==nums[j]:
        #                 f+=1
        #         if m<f:
        #             e=nums[i]
        #             m=f
        #     return e
        d={}
        for i in range(0,len(nums)):
            d[nums[i]]=d.get(nums[i],0)+1
        mc=0;mvc=0
        for k,v in d.items():
            if v>mc:
                mvc=k
                mc=v
        return mvc
            
        