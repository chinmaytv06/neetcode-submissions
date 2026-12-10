class Solution:
    def numIdenticalPairs(self, n: List[int]) -> int:
        count = 0
        i = 0
        while(i < len(n)):
            for j in range(i+1,len(n)):
                if n[i] == n[j]:
                    count+=1
            i+=1
        return count
        