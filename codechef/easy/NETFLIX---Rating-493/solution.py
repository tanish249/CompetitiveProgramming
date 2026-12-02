t=int(input())
for _ in range(t):
    a,b,c,d=map(int,input().split())
    nums=[a,b,c]
    n=len(nums)
    for i in range(n):
        for j in range(n-i-1):
            if nums[j]>nums[j+1]:
                nums[j],nums[j+1]=nums[j+1],nums[j]
    h=nums[1]+nums[2]
    if h>=d:
        print("YES")
    else:
        print("NO")