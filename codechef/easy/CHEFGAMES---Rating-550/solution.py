t=int(input())
for _ in range(t):
    nums=list(map(int,input().split()))
    h=sum(nums)
    if h==0:
        print("IN")
    else:
        print("OUT")