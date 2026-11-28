class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        s,e=0,len(numbers)-1
        while(s<e):
            sum=numbers[s]+numbers[e]
            if sum==target:
                return (s+1,e+1)
            if sum>target:
                e-=1
            else:
                s+=1
        
        