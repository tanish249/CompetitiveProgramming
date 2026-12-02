t=int(input())
for _ in range(t):
    nums=list(map(int,input().split()))
    n=len(nums)
    for i in range(n):
        for j in range(n-i-1):
            if nums[j]>nums[j+1]:
                nums[j],nums[j+1]=nums[j+1],nums[j]
    h=nums[0]+nums[1]
    g=nums[2]
    if g>h:
        print("YES")
    else:
        print("NO")