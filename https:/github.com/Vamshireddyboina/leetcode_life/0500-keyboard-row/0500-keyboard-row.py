class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        s='qwertyuiop'
        s1='asdfghjkl'
        s2='zxcvbnm'
        c=0
        d=[]
        for i in range(len(words)):
            c=0
            l=words[i].lower()
            k=len(words[i])
            if l[0] in s:
                for j in range(1,len(words[i])):
                    if l[j] in s:
                        c+=1
                if c+1==k:
                    d.append(words[i])
            elif  l[0] in s1:
                for j in range(1,len(words[i])):
                    if l[j] in s1:
                        c+=1
                if c+1==k:
                    d.append(words[i])
                
            elif  l[0] in s2:
                for j in range(1,len(words[i])):
                    if l[j] in s2:
                        c+=1
                if c+1==k:
                    d.append(words[i])
        return d


            
        