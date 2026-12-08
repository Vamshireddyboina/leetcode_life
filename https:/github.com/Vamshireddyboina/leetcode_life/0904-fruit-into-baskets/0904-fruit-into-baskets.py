class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        l=fruits
        mf=le=ri=0
        d={}
        while ri<len(l):
            f=l[ri]
            d[f]=d.get(f,0)+1
            while(len(d)>2):
                lf=l[le]
                d[lf]-=1
                le+=1
                if d[lf]==0:
                    d.pop(lf)
            mf=max(mf,ri-le+1)
            ri+=1
        return mf
        