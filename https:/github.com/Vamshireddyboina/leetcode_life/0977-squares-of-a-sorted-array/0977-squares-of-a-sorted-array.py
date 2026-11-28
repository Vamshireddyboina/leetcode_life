class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # def sqrt(n):
        #     return n*n
        s,e=0,len(nums)-1;res=[]
        while(s<=e):
            if pow(nums[s],2) > pow(nums[e],2):
                res.append(pow(nums[s],2))
                s+=1
            else:
                res.append(pow(nums[e],2))
                e-=1
                
        return res[::-1]
        
            

            