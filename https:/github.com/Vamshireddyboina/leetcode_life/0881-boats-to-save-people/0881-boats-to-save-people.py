class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        if len(people)==1:
            return 1
        else:
            k=sorted(people)
            ri=0
            le=len(k)-1
            c=0
            while(ri<=le):
                for i in range(len(k)-1):
                    if k[ri]+k[le]<=limit:
                        ri+=1
                        le-=1
                        c+=1
                        break
                    if k[ri]+k[le]>limit:
                        le-=1
                        c+=1
                        break
                
            return c

            
            
            