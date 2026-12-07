t=int(input())
for _ in range(t):
    a=int(input())
    nums=list(map(int,input().split()))
    log=[6,7,13,20,27,14,21,28]
    ans=[]
    for i in range(len(nums)):
        if nums[i] not in log:
            ans.append(nums[i])
    h=len(ans)
    print(h+8)