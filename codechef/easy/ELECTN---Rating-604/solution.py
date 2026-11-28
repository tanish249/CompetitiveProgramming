t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    nums=list(map(int,input().split()))
    count =0
    for i in range(len(nums)):
        if nums[i]>=b:
            count +=1
    print(count)