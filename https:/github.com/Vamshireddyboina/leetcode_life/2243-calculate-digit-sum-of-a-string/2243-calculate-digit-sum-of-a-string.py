class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while(len(s)>k):
            sums=[]
            for i in range(0,len(s),k):
                ss=s[i:i+k]
                ds=0
                for digit in ss:
                    ds+=int(digit)
                sums.append(str(ds))
            s="".join(sums)
        return s
        