t=int(input())
for _ in range(t):
    nums=list(map(int,input().split()))
    h=nums.count(1)
    g=nums.count(0)
    if h>g:
        print("YES")
    else:
        print("NO")