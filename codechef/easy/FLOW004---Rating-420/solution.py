t=int(input())
for _ in range(t):
    a=int(input())
    nums=list(map(int,str(a)))
    h=nums[0]+nums[-1]
    print(h)