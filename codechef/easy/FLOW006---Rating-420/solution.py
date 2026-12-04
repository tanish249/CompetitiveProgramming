t=int(input())
for _ in range(t):
    a=int(input())
    sum=0
    nums=list(map(int,str(a)))
    for i in range(len(nums)):
        sum += nums[i]
    print(sum)