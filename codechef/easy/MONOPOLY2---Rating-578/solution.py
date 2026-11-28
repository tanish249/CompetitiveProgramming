t=int(input())
for _ in range(t):
    nums=list(map(int,input().split()))
    nums.sort()
    h=nums[:3]
    g=sum(h)
    p=nums[-1]
    if p>g:
        print("YES")
    else:
        print("NO")