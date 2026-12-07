t=int(input())
for _ in range(t):
    a=int(input())
    p=list(map(int,input().split()))
    h=set(p)
    nums=list(h)
    n=len(nums)
    for i in range(n):
        for j in range(n-1-i):
            if nums[j]>nums[j+1]:
                nums[j],nums[j+1]=nums[j+1],nums[j]
    q=nums[-1]+nums[-2]
    print(q)