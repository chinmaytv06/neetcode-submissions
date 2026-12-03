class Solution:
    def majorityElement(self, n: List[int]) -> int:
        m = 0
        num = 0
        for i in range(len(n)):
            x = n.count(n[i])
            if x > m:
                m = x
                num = n[i]
        return num

        
        

        
             

