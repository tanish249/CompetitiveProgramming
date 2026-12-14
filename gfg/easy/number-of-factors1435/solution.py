class Solution:
    def countFactors(self, n: int) -> int:
        ans=[]
        for i in range(1,n+1):
            if n%i==0:
                ans.append(i)
        return len(ans)