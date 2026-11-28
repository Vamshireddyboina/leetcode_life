class Solution:
    def isFascinating(self, n: int) -> bool:
        f=str(2*n)
        s=str(3*n)
        res=s+f+str(n)
        if len(res)==9 and sorted(res)==list("123456789"):
            return True 
        return False
