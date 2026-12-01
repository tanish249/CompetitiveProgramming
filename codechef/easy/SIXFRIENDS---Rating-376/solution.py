t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    h=3*a
    if b>=h:
        print("YES")
    else:
        print("NO")