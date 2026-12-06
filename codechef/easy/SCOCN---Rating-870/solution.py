n=int(input())
nums=list(map(int,input().split()))
target=int(input())
ans=[]
count=0
for i in range(len(nums)):
    if nums[i]==target:
        ans.append(i)
        count+=1
if count==0:
    print(-1)
elif count==1:
    print(-2)
else:
    h=ans[1]
    print(h)