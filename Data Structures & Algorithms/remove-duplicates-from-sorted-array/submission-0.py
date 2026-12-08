class Solution:
    def removeDuplicates(self, n: List[int]) -> int:
        i=0
        j=1

        for j in range(1,len(n)):
            if n[i] != n[j]:
                i+=1
                n[i] = n[j]
       
        return i+1
        

