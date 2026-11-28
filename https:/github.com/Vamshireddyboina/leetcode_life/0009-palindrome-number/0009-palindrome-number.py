class Solution:
    def isPalindrome(self, x: int) -> bool:
        # if x<0:
        #     return False
        # else:
        # #     p=x;rev=0
        # #     while(x!=0):
        # #         r=x%10
        # #         rev=rev*10+r
        # #         x=x//10
        # #     if rev==p:
        # #         return True
        # #     else:
        # #         return False
            x=str(x)
            f=x[::-1]
            return f==x

            