class Solution:
    def armstrongNumber(self, n: int) -> bool:
        nums=list(map(int,str(n)))
        g=len(nums)
        ans=[]
        for i in nums:
            ans.append(i**g)
        h=sum(ans)
        if h==n:
            return True
        else:
            return False