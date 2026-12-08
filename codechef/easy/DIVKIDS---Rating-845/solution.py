t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    nums=list(map(int,input().split()))
    ans=[]
    for i in range(len(nums)):
        if nums[i]%b==0:
            ans.append(nums[i])
    if len(ans)==0:
        print(0)
    else:
        print(max(ans))
            