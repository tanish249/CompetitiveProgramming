t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    h=c*b
    if h>=a:
        print("YES")
    else:
        print("NO")