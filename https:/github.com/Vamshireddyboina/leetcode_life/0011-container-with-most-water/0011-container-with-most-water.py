class Solution:
    def maxArea(self, height: list[int]) -> int:
        le,ri=0,len(height)-1
        maxi=0
        while(le<ri):
            if height[le]<height[ri]:
                m=height[le]*(ri-le)
                maxi=max(maxi,m)
                le+=1
            else:
                    m=height[ri]*(ri-le)
                    maxi=max(maxi,m)
                    ri-=1
        return maxi
                
        