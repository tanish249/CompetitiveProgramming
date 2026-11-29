t=int(input())
for _ in range(t):
    a,b,c=map(int,input().split())
    h=min(a,b,c)
    g=(a+b+c)-h
    print(g)