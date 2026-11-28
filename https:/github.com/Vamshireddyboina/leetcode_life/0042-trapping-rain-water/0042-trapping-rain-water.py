class Solution:
    def trap(self, height: list[int]) -> int:
        tw=0
        le,ri=0,len(height)-1
        lm,rm=height[0],height[-1]
        while(le<ri):
            if height[le]<height[ri]:
                if height[le]>lm:
                    lm=height[le]
                tw+=(lm-height[le])
                le+=1
            else:
                if height[ri]>rm:
                    rm=height[ri]
                tw+=(rm-height[ri])
                ri-=1
        return tw

        