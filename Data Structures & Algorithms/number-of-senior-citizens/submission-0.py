class Solution:
    def countSeniors(self, d: List[str]) -> int:
        c=0
        for i in range(len(d)):
            x = int(d[i][11:13:1]) 
            if x > 60:
                c+=1
        return c