class Solution:
    def mergeAlternately(self, a: str, b: str) -> str:
        c = ""

        i=0 #a pointer
        j=0 #b pointer

        pick = 0 # a insert
        #pick = 1 b insert

        while i<=len(a)-1 and j<=len(b)-1:
            if pick == 0:
                #take a
                #i
                c += a[i]
                i+=1
                pick = 1
            else:
                #take b
                
                #j
                c += b[j]
                j+=1
                pick = 0
        while (i<=len(a)-1):
            c = c+a[i]
            i+=1

        while (j<=len(b)-1):
            c = c+b[j]
            j+=1

        return c