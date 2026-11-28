class Solution:
    def isPalindrome(self, s: str) -> bool:
        p=s.lower()
        a=[]
        for i in range(len(p)):
            if  p[i].isalnum():
                a.append(p[i])
        a="".join(a)
        print(a)
        b=a[::-1]
        return a==b
           