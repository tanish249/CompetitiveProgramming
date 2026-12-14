class Solution:
    def convertFive(self, n):
        nums=list(map(int,str(n)))
        ans=[]
        for i in range(len(nums)):
            if nums[i]==0:
                ans.append(5)
            else:
                ans.append(nums[i])
        h=int("".join(map(str,ans)))
        return h